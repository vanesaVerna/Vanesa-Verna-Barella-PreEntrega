from utils.helpers import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#login
def test_login(driver):
    #usuario y password
    login(driver, "standard_user", "secret_sauce")
    
    #redireccion a la pagina de ingresp
    assert "inventory.html" in driver.current_url

    #comprobar texto Products
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

#catalogo
def test_catalogo_productos(driver):
    #usuario y password
    login(driver, "standard_user", "secret_sauce")

    #comprobar texto Products
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")

    # validar al menos 1 producto
    assert len(productos) > 0

    #compruebo el nombre del primer producto
    nombre = productos[0].find_element(By.CLASS_NAME,"inventory_item_name").text
    assert nombre == "Sauce Labs Backpack"

    # ver menú izquierdo y comprobar una opcion
    driver.find_element(By.CLASS_NAME, "bm-burger-button").click()

    wait = WebDriverWait(driver, 10)

    opcion1 = wait.until(
        EC.visibility_of_element_located(
        (By.ID, "inventory_sidebar_link")
        )
    ).text
    assert opcion1 == "All Items"

#agregar productos
def test_agregar_al_carrito(driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)

    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    bnt_add = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add to cart')]"))
    )
    bnt_add.click()

    #validar carrito
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    #validar productos sumados
    producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert producto_carrito == nombre_producto






