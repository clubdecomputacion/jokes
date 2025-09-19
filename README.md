# Proyecto Jokes

Un pequeño sitio web hecho con **Flask** que muestra chistes de programación acompañados de imágenes aleatorias de [picsum.photos](https://picsum.photos/).

```
jokes/
├── README.md
├── Dockerfile
├── requirements.txt
├── app.py
├── jokes.json
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── index.html
    └── help.html
```

## Ejecución Local

1. Crea y activa un entorno virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Instala dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Ejecuta la aplicación:

   ```bash
   python app.py
   ```

   En tu navegador abre la página: [http://localhost:5000](http://localhost:5000)

## Ejecución con Docker

1. Construye la imagen:

   ```bash
   docker build -t jokes-app .
   ```

2. Corre el contenedor:

   ```bash
   docker run -p 5000:5000 jokes-app
   ```

   En tu navegador abre la página: [http://localhost:5000](http://localhost:5000)

