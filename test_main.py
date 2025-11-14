import re
from playwright.sync_api import Page, expect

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