import shutil
import os

os.remove("pdf1.pdf")
os.remove("voices.py")
shutil.copytree("pdfs" , "pdf") # copy the source to destenation ( only for folders)
shutil.rmtree("pdf") # delete the folder you give
shutil.copy("voice_module.py", "voices.py")
shutil.move("pdfs/new.pdf" , "pdf1.pdf")


os.remove("pdf1.pdf")
os.remove("voices.py")


