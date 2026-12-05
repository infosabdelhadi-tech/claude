import subprocess
exec(open('cover.py').read().split('# front 5.5x8.5')[0])
W,H=5.5,8.5
page(W,H,front_inner(W,H,1.0),'cf.html'); page(W,H,back(W,H),'cb.html')
for n,o in (('cf','couverture_avant_5.5x8.5'),('cb','couverture_arriere_5.5x8.5')):
    subprocess.run(['python3','-c',f"from weasyprint import HTML;HTML('{n}.html',base_url='.').write_pdf('../out/{o}.pdf')"],check=True)
    subprocess.run(f'pdftoppm -png -r 300 -singlefile ../out/{o}.pdf ../out/{o}',shell=True,check=True)
