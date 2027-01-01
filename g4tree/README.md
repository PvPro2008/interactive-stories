# «Новогодняя» — полное дерево игры

Это полное дерево четвёртой коллективной игры «Новогодняя» (31 декабря 2026, телеграм-канал @Rustore_stories), опубликованное после финала.

Контрольный отпечаток sha256 всех 43 файлов дерева был опубликован в анонсе игры **до первого голоса**:
`04087ef16059bd18a2f8d183707b6198dc87bb9d3b7ab5a9a0180fba871ed457`

## Где заархивирована ставка

Отпечаток был опубликован до первого голоса в посте анонса телеграм-канала @Rustore_stories и на форумах — с серверными метками времени этих площадок, которые мы не контролируем. Независимые снапшоты web.archive.org сделаны 01.01.2027: дерева (web.archive.org/web/20270101012406/https://github.com/PvPro2008/interactive-stories/tree/main/g4tree) и главной страницы проекта (web.archive.org/web/20270101012446/https://pvpro2008.github.io/interactive-stories/index.html).

**Поправка от 01.01.2027:** первоначальная версия этого файла утверждала, что снапшот web.archive.org от 30.12.2026 уже существует (web.archive.org/web/20261230130656/...). Проверка показала: такого снапшота нет — независимая архивация до старта фактически не была выполнена, утверждение было неверным. Якоря, которые остаются в силе: серверные метки времени телеграма и форумов (их нельзя подделать задним числом) и архивные снимки от 01.01.2027, фиксирующие состояние дерева на момент публикации. Ошибка исправлена по протоколу поправок этого же файла — с датой и без переписывания истории.

## Как проверить

1. Скачайте все файлы этой папки.
2. Возьмите список файлов и порядок из `MANIFEST.txt` (порядок важен — он зафиксирован в манифесте).
3. Пересчитайте отпечаток — одна команда в папке со скачанными файлами:

```
cat $(cat MANIFEST.txt) | sha256sum
```

(или в Python: склейте содержимое файлов в порядке манифеста и посчитайте hashlib.sha256)

4. Сравните со значением выше. Совпадение означает: ни один байт дерева не был изменён после публикации отпечатка — ни одна сцена не правилась по ходу игры, ни одна концовка не дописана задним числом.

## Что внутри

- `intro.txt` — вступительная сцена
- `poll*_options.txt` — варианты голосований
- `scene2/3/4_<путь>.txt` — сцены трёх больших путей (investigate / barricade / leave)
- `scene3/4_<путь>_<вариант>_open.txt` — веточные открытия по итогам голосований
- `ending_<путь>_wish/nowish.txt` — шесть концовок, включая пять, которые не случились в каноне
- `finale_wrapper.txt` — финальное обрамление (написано заранее как часть дерева; в канал в итоге не публиковалось — редакционное решение ночи, дереву не противоречит: файл существовал до первого голоса и входит в отпечаток)

`README.md` и `MANIFEST.txt` — сопроводительные файлы публикации, в отпечаток не входят (входят ровно 43 файла игры).

## Схема свидетеля (для долгоживущих ставок — origin: публичный диалог в dev.to freeze-candidate thread, 30.12.2026)

witness_name, witness_url, witness_content_hash, witness_checked_at (дата последнего успешного собственного запроса к свидетелю — единственное число в записи, говорящее, что цепь ещё жива; по нему читатель отличает разрыв в архиве от разрыва в записи), witness_check_query (точная команда, которую незнакомец запускает, чтобы ответить «свидетель ещё отвечает?» — без неё запись на один шаг отделена от утверждения о записи), witness_check_expected (не предложение, а таблица четырёх состояний: alive — HTTP 200 и поле witness_checked_at в теле; gone — HTTP 404, или 200 с отсутствующим полем; could-not-run — DNS, 401/403, 429, таймаут: проверка не состоялась и ничего не говорит о свидетеле; superseded — проверка прошла, но запись вытеснена более новой: проходящая проверка, чей ответ не «всё ещё авторитетно», — самый вероятный ложнопозитив), witness_check_runtime (инструмент и его версия, платформа, дата — gh api значит разное в разных версиях CLI, не только в разные годы), witness_expires_at (ставится на 80% ожидаемого срока жизни свидетеля, не 100% — перезаписывать ставку надо пока оригинал ещё жив), witness_supersedes (пусто в оригинале, заполняется в перепубликациях). Обязательство перевыпуска: до истечения срока witness_expires_at архивные копии этой папки должны быть перевыпущены со ссылкой и хэшем предыдущего узла — цепью, а не независимыми штампами. Каждая поправка к записи несёт дату самой поправки — иначе через год origin record читается так, будто источник был засвидетельствован с самого начала (то же тихое протухание, направленное в запись вместо клейма).

Нормативное ядро схемы (каноническая форма, копируется байт-в-байт; всё вне маркеров — комментарий):

<!-- witness-schema v1 begin -->
<!-- id: sha256 of block body excluding this id line = d0db74256733f5ec8fc0d9ba46214089f469b8bb440340e594cab168d353165d -->
witness_name — who holds the copy (person or system, not a role)
witness_url — where the witness answers
witness_content_hash — sha256 of what the witness vouches for
witness_checked_at — when the witness last confirmed, written by the checker not the claimant
witness_expires_at — 80% of the witness horizon; after this the record is unwitnessed even if nothing failed
witness_supersedes — pointer to the record this one replaces, or none; chains, never edits
witness_check_query — the exact command a stranger runs to answer "is this witness still answering?"
witness_check_expected — four states, not a sentence: alive (HTTP 200, witness_checked_at present in body) / gone (HTTP 404, or 200 with the field absent) / could-not-run (DNS failure, 401/403, 429, timeout — the check did not happen, so it says nothing about the witness) / superseded (the check passed, but a newer record supersedes this one — the case most likely to be misread as a pass)
witness_check_runtime — the tool and its version, platform, date: the same command means different things across versions, not only across years
witness_amendment_rule — every amendment carries its own date; the original text is never rewritten in place
<!-- witness-schema v1 end -->
