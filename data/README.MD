# APP PARA DECODIFCAR LAS CANCIONES CODIFICADAS QUE LE HA PASADO MARTA A FINA 

## by Sara (AU Creator and head master of the idea) & Almudena (I+D technologies  engineering)

Ahora fuera ya los formalismos. Holi Sara ;)

Previo a usar la app tenemos que hacer lo siguientes: 

1) Instalar la version 3.10.12 de python (la misma que tengo yo instalada para realizar este proyecto)

2) abrimos el powershell dentro del directorio donde tengamos nuestra carpeta codec_app

3) Ahora centro de la terminal (powershell) ponemos lo siguiente: 
    sudo apt install python3-venv
    python3 -m venv [nombre del enetono]

    Si estas con un powersheell de Linux es: source [nombre del enetono]/bin/activate

    Si estas con un powersheel de Windows es: [nombre del enetono]/Scripts/activate 

    Con el entonor ya activado hacemos la siguiente linea: 

    pip install -r conf/requirements.txt 

    Y ya estaria! 

3.5) pyinstaller --noconfirm --onefile --windowed --name CodecApp.exe --collect-all PySide6.QtMultimedia --add-data "conf;conf" --add-data "videos_secret;videos_secret" --add-data "images;images" --add-data "audio;audio" --add-data "videos;videos" main.py




4) Probar y usar la app como quieras 

PAra ti he hecho el .exe para que no tengas que hacer nada y solo ejecutarlo 




A ver te explico el funcionamiento interno que lleva todo para simular todo: 

Cuando clickas en una de las canciones, comienza el proceso de codificacion de esa cancion con los datos que hay puesto en el csv: codec_app/conf/canciones_mensajes_timepo.csv 

Que son basicamente: el mensaje de marta y el tiempo de inicio donde esta parte se tiene que dar. Como si marta lo hubiese mandaod codifcaco y con la version original tambien. Y posteriormente hay dos versiones o solo 1 no lo se: 
    Version 1: la decodifcacion se hace inmediatamente despues (esta es la version que nos quedamos)

    Version 2: la decodifcacion se hace cuando clickas un boton que pone DECODEC que activaria la funcion (es un flag de 1 y 0 de activación alta, si es 1 se hace la decodec y al acabar vuelve a 0, si)


## AHORA ES DONDE EMPIEZA LO QUE HARIA FINA

Fina lo que haria seria revisar la canción, comprobando porque suena diferente, realziando una trasnformada de fourier para poder ver la frecuencia (esto es asi porque las notas donde se modificacn en la frecuencia que es el tono, Marta sube y baja la tonalidad de las notas para mandar el mensaje)

Al comprobar esto, lo que hace Fina seria coger ambas veriones, hacer la transformada de fourier (FFT) y probar a ver que sale de la comparación en donde le daria que en ese segmente: hay tonos subidos dos ocatavas y tonos bajados dos octavas como si siguieran un patron, UN PATRON BINARIO 

Lo pasaria a binario (aqui el proceso mensatal que lleve ella), al comprobar que esos binarios son un multiplo de 8 (lo tipico) veria que no tendria al pasarlo a decimal y luego ver las letras que salen

Probaria a hacerlo con 16 bits por numero (COSA QUE SI FUNCIONA)** 
Con esto, haria la "traducción" de binario a decimal Y LUEGO DECIDE PROBAR HA HACER LA TRADUCCIÓN ASCII ***, lo que le da es una palabra QUE AHORA SI TIENE SENTIDO y aqui ya es Fina quien tiene que formar la frase 


** A ver esto lo explico: en binario tu puedes formar numero con un grupo de bits (4, 8, 16, etc), estos grupos lo que hace es que tu juntas el Nbits que sea numeros (1's & 0's) y eso lo que haces es traducirlo a decimal 

*** ASCII: es el lenguje maquina que permitamandar hacer las traducciones de letra y simbolo a decimal y de decimal a binario y viceversa, es lo que permite por ejemplo el uso de teclado. 

## COMO MIERDA SE EJECUTA ESTO
vale tu metete en la carpeta raiz, es decir en donde esta puesto este readme y con shift +click drecho abres un deplegble que pone GIT y abajo abrir powershell, click a esto segundo

en el powershell pones el siguiente comando dist/AudioDecoder.exe 
y ya lo tienes 

Y ahora solamente SIGUE SCROLEANDO SIGUE SCROLEANDO SIGUE SCROLEANDO SCROLEANDOOOO















Hola de nuevo... heheh...
para ver si has leido todo y estas aqui abajo, te dejo la lista de codigos secretos que ya has probado: 
konami
geek"
pedro
mafin
marloe
finavalero

Los demas los vas a tener que econtrar tu... o preguntarme ;)





