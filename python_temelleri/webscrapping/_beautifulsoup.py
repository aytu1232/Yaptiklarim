html_doc = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>İlk web sayfam</title>
</head>
<body>
    <li>Menü 1</li>
    <li>Menü 2</li>
    <li>Menü 3</li>
    <li>Menü 4</li>
<h1>
        Python Kursu
</h1>

    <div class="grup1">
        <h2>
            Programlama
        </h2>
        <ul>
            <li>Menü 1</li>
            <li>Menü 2</li>
            <li>Menü 3</li>
            <li>Menü 4</li>
</ul>
</div>
        <div class="grup2">
        <h2>
            Programlama
        </h2>
        <ul>
            <li>Menü 1</li>
            <li>Menü 2</li>
            <li>Menü 3</li>
            <li>Menü 4</li>
        </ul>
    </div>
    <img src="" alt="">
</body>
</html>
"""

from bs4 import BeautifulSoup

soup = BeautifulSoup(html_doc, 'html.parser')


result = soup.prettify()

print(result)