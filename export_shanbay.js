/**
 * 在扇贝网页版的浏览器控制台里运行，导出「在学单词」为 shanbay_words.json
 *
 * 使用步骤：
 *  1. 用 Chrome / Safari 打开 https://web.shanbay.com 并登录
 *  2. 进入「单词学习 → 在学单词」页面
 *  3. 打开开发者工具（Mac: ⌘ + ⌥ + I）→「控制台」
 *  4. 把下面整段代码粘贴进去，回车
 *
 * 原理：网页自己会用 window.bays4.d() 解密接口返回的数据，我们直接借用它。
 */
(async () => {
  // ---- 需要你改的地方 ----------------------------------------------
  // 词书 ID：在开发者工具 → 网络 里找 learning_items 请求，
  // URL 中 user_material_books/ 后面那一段就是（例如 segle）
  const BOOK_ID = "segle";
  // -------------------------------------------------------------------

  const ITEMS_PER_PAGE = 20;
  const DELAY_MS = 300; // 每页之间的间隔，别请求太猛

  const base =
    `https://apiv3.shanbay.com/wordsapp/user_material_books/${BOOK_ID}` +
    `/learning/words/learning_items?ipp=${ITEMS_PER_PAGE}&order_by=UPDATED_AT&order=DESC`;

  const words = [];
  let page = 1;
  let total = Infinity;

  while (words.length < total) {
    const res = await fetch(`${base}&page=${page}`, { credentials: "include" });
    const json = await res.json();

    // 返回的 data 是加密字符串，用网页自带的函数解密
    let data = window.bays4.d(json.data);
    if (typeof data === "string") data = JSON.parse(data);

    total = data.total;
    if (!data.objects.length) break; // 没有更多数据了

    words.push(...data.objects);
    console.log(`第 ${page} 页完成：${words.length}/${total}`);
    page++;
    await new Promise((resolve) => setTimeout(resolve, DELAY_MS));
  }

  // 触发浏览器下载
  const blob = new Blob([JSON.stringify(words, null, 2)], {
    type: "application/json",
  });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "shanbay_words.json";
  link.click();

  console.log(`导出完成，共 ${words.length} 个单词`);
})();
