import re
from playwright.sync_api import Page, expect
from dotenv import load_dotenv
import os

load_dotenv( override=True )

# Acceder a las variables
EMAIL = os.getenv("WISPRO_EMAIL")
PASSWORD = os.getenv("WISPRO_PASSWORD")

def test_test_wispro(page:Page):
    url_destino = "https://cloud.wispro.co/sign_in"

    # 1. Navegar a la URL
    print(f"Navegando a: {url_destino}")
    page.goto(url_destino)
    # 2. Asertar que la URL es la correcta (Playwright espera automáticamente)
    expect(page).to_have_url(url_destino)
    # 3. Asertar que la página contiene un texto clave (opcional)
    # Esto verifica que el contenido de inicio de sesión se cargó
    expect(page.get_by_text("Iniciar sesión")).to_be_visible()
    print("¡Navegación y verificación exitosa!")
    
def test_tomar_captura_login(page: Page):
    """
    Navega a la URL de inicio de sesión de Wispro y toma una captura de pantalla.
    """
    url_destino = "https://cloud.wispro.co/sign_in"
    nombre_archivo = "login_wispro.png"

    print(f"Navegando a: {url_destino}")
    
    # Navegar a la URL
    page.goto(url_destino)
    
    # Esperar a que el elemento clave esté visible (Buena práctica)
    expect(page.get_by_text("Iniciar sesión")).to_be_visible()

    # 1. Tomar la captura de pantalla
    # El archivo se guardará con el nombre 'login_wispro.png' en la raíz del proyecto.
    page.screenshot(path=nombre_archivo)
    
    print(f"¡Captura de pantalla guardada exitosamente como '{nombre_archivo}'!")
    
    # Opcional: Confirmar que la URL es la correcta
    expect(page).to_have_url(url_destino)

def test_login_y_captura_dashboard(page: Page):
    """
    Navega a la página de Wispro, inicia sesión usando credenciales de .env, 
    y toma una captura de pantalla del dashboard.
    """
    url_destino = "https://cloud.wispro.co/sign_in"
    nombre_captura_dashboard = "dashboard_wispro.png"
    nombre_captura_dashboard2 = "dashboard_wispro_2.png"
    
    if not EMAIL or not PASSWORD:
        raise ValueError("EMAIL o PASSWORD no están definidos. Revisa tu archivo .env.")

    print(f"Navegando a: {url_destino}")
    page.goto(url_destino)

    # 1. Localizar y rellenar los campos
    email_input = page.get_by_placeholder("Email") 
    password_input = page.get_by_placeholder("Contraseña")
    login_button = page.get_by_role("button", name="Ingresar")

    print(f"Rellenando campos y haciendo clic en Iniciar sesión...")
    email_input.fill(EMAIL)
    password_input.fill(PASSWORD)
    
    page.screenshot(path=nombre_captura_dashboard)
    

    # 2. Hacer clic en el botón de login para enviar el formulario
    login_button.click() 
    # Esta es la acción que envía las credenciales.

    # 3. Esperar a que la navegación termine y el dashboard cargue
    # Playwright esperará automáticamente a que la página cambie.
    # Podemos esperar a que un elemento típico del dashboard sea visible.
    
    # --- VERIFICACIÓN DE LOGIN EXITOSO ---
    # *Nota*: Aquí necesitas un selector que sea único de la página post-login.
    # Por ejemplo, si el dashboard tiene un enlace que dice "Dashboard" o "Clientes":
    try:
        # Esto espera 10 segundos a que la URL deje de ser la de login, indicando éxito.
        page.wait_for_url(lambda url: "sign_in" not in url, timeout=30000) 
        print("Login exitoso. Navegando al dashboard.")
    except Exception as e:
        print(f"Error al verificar la navegación: Puede que el login haya fallado o el tiempo de espera se agotó.")
        # Si el login falla, podemos tomar una captura del error para debug
        page.screenshot(path="error_login.png")
        raise e
        
    # 4. Tomar la captura de pantalla del dashboard
    page.screenshot(path=nombre_captura_dashboard2)
    print(f"¡Captura del dashboard guardada como '{nombre_captura_dashboard2}'!")
    
    
    
    
    