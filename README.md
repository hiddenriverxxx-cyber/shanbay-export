# shanbay-export

[中文](#shanbay-export) | [English](#english)

把自己在[扇贝单词](https://web.shanbay.com)里「在学单词」导出成 CSV 的小工具。

流程分两步：

1. **浏览器里拉数据**：`export_shanbay.js` 在扇贝网页版的控制台运行，借用网页自带的解密函数，把所有单词下载成 `shanbay_words.json`。
2. **Python 整理成表格**：`shanbay_to_csv.py` 把 JSON 转成 CSV。

## 使用方法

### 第 1 步：导出 JSON

1. 浏览器打开 <https://web.shanbay.com> 并登录，进入「单词学习 → 在学单词」。
2. 打开开发者工具（Mac：`⌘ + ⌥ + I`），切到「网络」，刷新页面，找到名为 `learning_items` 的请求，URL 里 `user_material_books/` 后面那一段就是你的**词书 ID**。
3. 把 `export_shanbay.js` 顶部的 `BOOK_ID` 改成你的词书 ID。
4. 切到「控制台」，粘贴整个脚本，回车。跑完会自动下载 `shanbay_words.json`。

### 第 2 步：转成 CSV

需要 Python 3.9 或以上，只用标准库，不用装任何包。

```bash
python3 shanbay_to_csv.py shanbay_words.json
```

会在同目录生成 `shanbay_words.csv`（用 Excel / Numbers 直接打开，也可导入 Anki）。
可选参数：`-o 路径` 指定输出文件。

CSV 的列：单词、美音、释义、熟悉度、不认识次数、开始学习、上次复习。想增删列，改 `shanbay_to_csv.py` 里 `convert()` 的字典即可。

## 注意

- 扇贝没有官方开放 API，本工具依赖网页版的内部接口，扇贝改版后可能失效。
- 脚本只在你自己的浏览器里读取你自己的数据。**不要把 Cookie / auth_token 提交到 GitHub**。
- 导出的 JSON / CSV 是个人学习数据，已在 `.gitignore` 里排除。

## English

A small tool to export the words you are learning on [Shanbay](https://web.shanbay.com) (扇贝单词) to a CSV file.

It works in two steps:

1. **`export_shanbay.js`** runs in your browser console on the Shanbay web app. It reuses the page's own decrypt function to download all your words as `shanbay_words.json`.
2. **`shanbay_to_csv.py`** turns that JSON into a CSV you can open in Excel / Numbers or import into Anki.

### Usage

1. Log in at <https://web.shanbay.com> and open the "learning words" page.
2. Open DevTools → Network, reload, and find the `learning_items` request. The part after `user_material_books/` in its URL is your **book ID**.
3. Put your book ID into `BOOK_ID` at the top of `export_shanbay.js`, paste the whole script into the Console, and press Enter.
4. Convert the downloaded file (Python 3.9+, no dependencies):

```bash
python3 shanbay_to_csv.py shanbay_words.json
```

### Notes

- Shanbay has no public API. This tool relies on internal endpoints of the web app and may break when the site changes.
- Everything runs in your own browser with your own login. **Never commit your cookie or auth token.**
- Exported JSON / CSV files are personal data and are ignored by `.gitignore`.

## License

MIT
