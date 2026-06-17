# EJERCICIO 10 - MI PRIMERA IA: DETECTOR DE SPAM

# INSTALAR LIBRERÍA: python -m pip install scikit-learn numpy

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

#1. DATOS DE ENTRENAMIENTO
correos = [
    #SPAM
    "Gana dinero fácil desde casa, ¡registrate ya!",
    "Premio especial: haz clic para reclamar tu regalo gratis",
    "Oferta urgente: 90% descuento por tiempo limitado",
    "Gana $1000 al dia trabajando desde tu celular",
    "Click aqui para obtener tu credito aprobado al instante", 
    "¡Felicidades! Eres el ganador de nuestro sorteo especial",
    "Compra ahora y recibe envio gratis por 24 horas",
    "Inversión garantizada: duplica tu dinero en 7 dias",
    # NO SPAM
    "Reunión de equipo mañana a las 9am en la sala 3",
    "Tu factura del mes de enero está lista para pagar",
    "Te recuerdo entregar el proyecto antes del viernes",
    "Hola, ¿Cómo te fue en el examen de matemáticas?",
    "El partido de fútbol del colegio en este Sábado",
    "Aqui tienes los apuntes de la clase de hoy",
    "¿Puedes revisar el informe antes de enviarlo?",  
    "La biblioteca estará cerrada el Lunes por mantenimiento",
]
etiquetas = [1,1,1,1,1,1,1,1, #1 = SPAM
             0,0,0,0,0,0,0,0, #0 = NO SPAM
            ]

#2 VECTORIZAR TEXTO (TF-IDF)
#Convierte palabras en números que la IA puede entender
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(correos)
y = np.array(etiquetas)

#3. DIVIDIR: ENTRENAMIENTO (80%) Y PRUEBA (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#4. ENTRENAR EL MODELO
modelo = MultinomialNB()
modelo.fit(X_train, y_train)
print("Modelo entrenado correctamente.")

#5. EVALUAR LA PRECISIÓN
predicciones = modelo.predict(X_test)
precision = accuracy_score(y_test, predicciones)
print(f"\n Precisión del modelo: {precision *100:.1f}%")

#6. PROBAR CON CORREOS NUEVOS
nuevos = [
    "Haz clic para ganar un iphone gratis ahora mismo",
    "La tarea de quimica es para el próximo Lunes",
    "Inversión sin riesgo: gana millones desde casa", 
    "El ensayo debe entregarse en formato PDF",
]

X_nuevo = vectorizer.transform(nuevos)
resultados = modelo.predict(X_nuevo)

print("\n Clasificación de correos nuevos:")
print("-" * 50)
for correo, res in zip(nuevos, resultados):
    etiq = "SPAM" if res == 1 else "Legitimo"
    print(f"{etiq}) | {correo[:45]}...")  

#7. MODO INTERACTIVO
print("\n Escribe un correo para clasificarlo (escribe 'salir' para terminar):")
while True:
    texto = input("\nCorreo: ")
    if texto.lower() == "salir": 
        break
    vec = vectorizer.transform([texto])
    pred = modelo.predict(vec)[0]
    print(f" La IA dice: {'SPAM' if pred == 1 else 'Correo Legitimo'}") 
