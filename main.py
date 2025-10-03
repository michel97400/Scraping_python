from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import pandas as pd


driver = webdriver.Chrome()

driver.get("https://distilleriechatel.com/collections/all")
assert "Produits" in driver.title

Title = []
Price = []
Cat = []

card_produit = driver.find_elements(By.CSS_SELECTOR, '.product-card')

for i, produit in enumerate(card_produit):

    title = produit.find_element(By.CSS_SELECTOR, '.title.t-mea.color-black.fw-bold')
    Title.append(title.text)
    price = produit.find_element(By.CLASS_NAME, 'price')
    Price.append(price.text)
    cat = produit.find_element(By.CSS_SELECTOR, '.category.t-lg.a-wrapper')
    Cat.append(cat.text)

dict = {
    "Title":Title,
    "Price":Price,
    "Categorie":Cat
}

df = pd.DataFrame(dict)

df.to_csv('Chatel_scrap.csv', encoding='utf-8')
driver.close()

df_chatel = pd.read_csv('Chatel_scrap.csv', encoding='utf-8')
df_filter = df_chatel.dropna()

df_filter.to_csv('Chatel_scrap.csv')

print(df_filter)