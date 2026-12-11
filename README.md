# ZoteGrep 便携版（Windows）

给 Zotero 做本地全文检索：搜 PDF 正文、页码、标注和笔记，支持 `NEAR/5`、精确短语等语法。

本仓库提供**免安装打包脚本**和**启动入口**。打包产物不依赖 Python，另一台 Windows 电脑解压后双击即可使用。

## 另一台电脑怎么用

1. 下载 Release 里的 `ZoteGrep-Portable-win64.zip`（或自行按下面步骤构建）。
2. 解压到一个固定目录，例如 `D:\ZoteGrep`。
3. 双击 `Start-ZoteGrep.bat`。首次运行会自动打开浏览器 `http://localhost:21824`。
4. 点右上角齿轮 **Settings** → **Add a library**：

   | 字段 | 填什么 |
   | --- | --- |
   | Name | 随便起，如 `我的Zotero` |
   | Library type | `User (personal library)` |
   | API key | 在 zotero.org 创建的只读密钥 |
   | Library ID | 你的 Zotero 用户 ID（一串数字） |

5. 点 **Add library**，程序会同步并建索引，完成后即可搜索。

> 关闭方法：关掉标题为 `ZoteGrep Server` 的黑色控制台窗口。

### 怎么拿 API key 和 用户 ID

打开 <https://www.zotero.org/settings/security#applications> 并登录：

- **用户 ID**：在 `Create new private key` 下面，`Your user ID is 1234567` 那串数字。
- **API key**：点 `Create new private key`，名称随意，只勾选 `Allow library access` 和 `Allow notes access`，**不要勾写权限**，保存后复制那串随机字符。密钥只显示一次，丢了就重建一个。

密钥等同于密码。它只保存在本机 `data/config.json`，**不要把这个文件提交到 GitHub 或发给别人**。

### 关于 Zotero 附件

程序优先读取本机 `%USERPROFILE%\Zotero\storage` 里的 PDF（启动脚本会自动检测）。如果另一台电脑也用坚果云 WebDAV 同步 Zotero，装好 Zotero 并完成同步后，本机附件目录就绪，索引就能覆盖全文。

没有本机附件的条目会尝试从 zotero.org 下载；上传在 WebDAV 而非 Zotero Storage 的附件无法通过官方 API 取得，这部分需要本机有 Zotero 同步副本。

扫描版 PDF 需要 Tesseract OCR（可选），未安装时这些页面无法搜索文字。

## 本机重新构建

需要 Python 3.10+、Git，以及可访问 GitHub / PyPI 的网络。

```bash
pip install -r requirements.txt
python build.py
```

产物在 `dist/ZoteGrep-Portable-win64.zip`。构建脚本会：

1. 拉取 `marcpinet/zotegrep` 上游源码（GitHub 版支持读取本机 Zotero 附件目录）；
2. 用 PyInstaller 生成独立 exe 目录，网页静态资源一并打入；
3. 附上启动脚本和说明，打成 zip。

## 隐私

- 仓库不含任何 API key、用户 ID、PDF 或索引数据库。
- `.gitignore` 排除了 `data/`、`config.json`、`search.db`、`pdfs/`、`dist/`。
- 程序只监听 `127.0.0.1`，不对外网开放。
