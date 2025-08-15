Con respecto a la aplicación app

Si bien se utiliza el agente CodeAgent , conectado a Groq. Se utilizan monitores para ver el 
la trazabilidad de las acciones del agente.



El segundo ejemplo app1.py

Tiene un archivo Dockerfile, que crea la imagen y se necesita el docker desktop se encuentre arriba

ejecutar el siguiente comando estando en la misma carpeta donde se encuentra el Docker file

docker build -t smolagents-custom:latest .

Esto crea la imagen con el nombre correspondiente

Luego si se ejecuta app1, basicamente es un clase que crea el sandbox que es un instancia de esa
imagen y uego ejecuta el codigo del agente correspondiente

