/**
 * ElevenLabs TTS -> local MP3 + word timings.
 *   npx tsx scripts/tts.ts <book> <script.json> [--voice fr-female-helene] [--stability 0.5] [--similarity 0.75] [--dry-run]
 * script.json: {"id":"A-30s","language":"fr","text":"approved narration..."}
 * Key: ELEVENLABS_API_KEY from env / .env (never logged). Output: books/<book>/audio/<id>.mp3 + subtitles/<id>.words.json
 */
import {readFileSync, writeFileSync, existsSync, mkdirSync} from 'node:fs';
import {join, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
type Word = {text: string; start: number; end: number};

export const loadEnv = () => {
  const p = join(ROOT, '.env');
  if (!existsSync(p)) return;
  for (const l of readFileSync(p, 'utf8').split('\n')) {
    const m = l.match(/^\s*([A-Z_]+)\s*=\s*(.*)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
};

/** Split on sentence boundaries so no request exceeds maxChars. Never cuts mid-sentence. */
export const splitScript = (text: string, maxChars: number): string[] => {
  const sentences = text.replace(/\s+/g, ' ').trim().match(/[^.!?…]+[.!?…]+["»”]?|[^.!?…]+$/g) ?? [];
  const out: string[] = [];
  let cur = '';
  for (const s of sentences.map((x) => x.trim())) {
    if (s.length > maxChars) throw new Error(`Sentence longer than ${maxChars} chars: "${s.slice(0, 40)}…"`);
    if ((cur + ' ' + s).trim().length > maxChars) { out.push(cur); cur = s; } else cur = (cur + ' ' + s).trim();
  }
  if (cur) out.push(cur);
  return out;
};

/** Character-level alignment -> word timings. */
export const charsToWords = (chars: string[], starts: number[], ends: number[], offset = 0): Word[] => {
  const words: Word[] = [];
  let cur = '', s = 0, e = 0;
  chars.forEach((c, i) => {
    if (/\s/.test(c)) { if (cur) words.push({text: cur, start: s + offset, end: e + offset}); cur = ''; return; }
    if (!cur) s = starts[i];
    cur += c; e = ends[i];
  });
  if (cur) words.push({text: cur, start: s + offset, end: e + offset});
  return words;
};

const arg = (n: string, d?: string) => { const i = process.argv.indexOf(`--${n}`); return i > 0 ? process.argv[i + 1] : d; };

const main = async () => {
  loadEnv();
  const [book, scriptPath] = process.argv.slice(2);
  if (!book || !scriptPath) throw new Error('usage: tts.ts <book> <script.json> [--voice key] [--dry-run]');
  const cfg = JSON.parse(readFileSync(join(ROOT, 'voices.config.json'), 'utf8'));
  const script = JSON.parse(readFileSync(scriptPath, 'utf8')) as {id: string; language: string; text: string};
  const voiceKey = arg('voice', cfg.per_language_default[script.language]);
  const voice = cfg.voices[voiceKey ?? ''];
  if (!voice) throw new Error(`Unknown voice "${voiceKey}"`);
  const d = cfg.defaults;
  const chunks = splitScript(script.text, d.max_chars_per_request);
  console.log(`voice=${voiceKey} model=${d.model_id} chunks=${chunks.length} chars=${script.text.length}`);
  if (process.argv.includes('--dry-run')) { chunks.forEach((c, i) => console.log(`[${i + 1}] ${c.length} chars`)); return; }

  const key = process.env.ELEVENLABS_API_KEY;
  if (!key) throw new Error('ELEVENLABS_API_KEY is not set (env or .env).');
  const dir = join(ROOT, 'books', book);
  for (const sub of ['audio', 'subtitles']) mkdirSync(join(dir, sub), {recursive: true});
  const parts: string[] = []; const words: Word[] = [];
  let offset = 0;
  for (const [i, text] of chunks.entries()) {
    const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voice.voice_id}/with-timestamps?output_format=${d.output_format}`, {
      method: 'POST', headers: {'xi-api-key': key, 'content-type': 'application/json'},
      body: JSON.stringify({text, model_id: d.model_id, voice_settings: {
        stability: Number(arg('stability', d.stability)), similarity_boost: Number(arg('similarity', d.similarity_boost)),
        style: d.style, use_speaker_boost: d.use_speaker_boost}}),
    });
    if (!res.ok) throw new Error(`ElevenLabs HTTP ${res.status}: ${(await res.text()).slice(0, 200)}`); // key never printed
    const j = await res.json() as {audio_base64: string; alignment: {characters: string[]; character_start_times_seconds: number[]; character_end_times_seconds: number[]}};
    const part = join(dir, 'audio', `${script.id}.part${i}.mp3`);
    writeFileSync(part, Buffer.from(j.audio_base64, 'base64')); parts.push(part);
    const a = j.alignment;
    words.push(...charsToWords(a.characters, a.character_start_times_seconds, a.character_end_times_seconds, offset));
    offset += a.character_end_times_seconds.at(-1) ?? 0;
  }
  const out = join(dir, 'audio', `${script.id}.mp3`);
  const list = join(dir, 'audio', `${script.id}.concat.txt`);
  writeFileSync(list, parts.map((p) => `file '${p}'`).join('\n'));
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c:a', 'libmp3lame', '-b:a', '128k', out]);
  if (r.status !== 0) throw new Error('ffmpeg concat failed');
  writeFileSync(join(dir, 'subtitles', `${script.id}.words.json`), JSON.stringify(words, null, 1));
  console.log(`wrote ${out} (${words.length} words)`);
};
if (process.argv[1]?.endsWith('tts.ts')) main().catch((e) => { console.error(String(e.message ?? e)); process.exit(1); });
