# Steps for use the app in Mac or Linux

1) Install Python version 3.10.12 (the same version I have installed for this project).

2) Open PowerShell within the directory where your `codec_app` folder is located.

3) Now, in the terminal (PowerShell), enter the following:
    sudo apt install python3-venv
    python3 -m venv [environment_name]

    If you are using a Linux-based shell, run: source [environment_name]/bin/activate

    If you are using a Windows-based shell, run: [environment_name]/Scripts/activate

    Once the environment is activated, run the following command:

    pip install -r conf/requirements.txt
    
After that, run in CMD `python main.py`



extra step, for create the build: 
`pyinstaller --noconfirm --onefile --windowed --name AudioDecoder2.exe --collect-all PySide6.QtMultimedia --add-data "conf;conf" --add-data "videos_secret;videos_secret" --add-data "images;images" --add-data "audio;audio" --add-data "videos;videos" --add-data "conf;conf" main.py`

