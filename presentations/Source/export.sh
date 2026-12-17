set -e
python Source/deck.py
soffice -env:UserInstallation=file:///tmp/campusfixshow --headless --convert-to pdf --outdir . CampusFix_Presentation_Static.pptx
mv CampusFix_Presentation_Static.pdf CampusFix_Presentation.pdf
python Source/preview.py
