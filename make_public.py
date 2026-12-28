# Собирает programmy/index.html (без цен, для закрепа) из index.html. Запуск: python3 make_public.py
s = open('index.html', encoding='utf-8').read()
def r(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b)
r('<html lang="ru">', '<html lang="ru" data-public>')
r('<title>Рена — Секреты стройности</title>', '<title>Рена — программы и консультации</title>')
r('<h2 class="h2">Соберите свой <em>путь</em></h2>', '<h2 class="h2">Выберите свой <em>путь</em></h2>')
s = s.replace('Услуги и цены', 'Программы и консультации')
r('<details><summary>Как проходит оплата?</summary><p>Соберите услуги в «Мой путь» и отправьте заявку. Я свяжусь с вами в Telegram, подтвержу время и пришлю ссылку на оплату.</p></details>',
  '<details><summary>Как узнать цену и оплатить?</summary><p>Напишите мне в личку Telegram @rena722 название программы или консультации. Я пришлю цены, расскажу про рассрочку и пришлю ссылку на оплату.</p></details>')
import re
s = re.sub(r"price:(\d+)", lambda m: 'price:0' if m.group(1)=='0' else 'price:0, ask:true', s)
s = re.sub(r"old:\d+,?\s*", '', s)
import os; os.makedirs('programmy', exist_ok=True); open('programmy/index.html', 'w', encoding='utf-8').write(s)
print('programmy/index.html готов')
