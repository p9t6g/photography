# 摄影作品画廊

一个简洁的照片画廊网站：照片按原始比例排成整齐的行，点击可放大，用键盘方向键或手机左右滑动翻看。

## 怎么加照片
把照片（jpg / png / webp）放进 `photos` 文件夹就行。
想分相册的话，在 `photos` 里建子文件夹，比如 `photos/风光/`、`photos/人像/`，网站顶部会自动出现相册切换。
想给照片加标题，就把文件改成中文名，比如 `西湖晨雾.jpg` 会显示「西湖晨雾」。相机原始编号（如 DSC_0096）不会显示。
照片按拍摄时间排列，最新的在前。建议上传前先缩小到长边 2560 像素左右，网页打开更快。

## 怎么改网站标题
打开 `config.js`，改里面的文字。

## 发布
推送到 GitHub 后，GitHub 会自动生成预览图并发布网站（GitHub Pages，免费）。
第一次需要在仓库的 Settings → Pages 里把 Source 设为 **GitHub Actions**。

## 本地预览（可选）
需要 Python 和 Pillow（`pip install pillow`），然后运行 `python preview.py`，打开 http://localhost:8000。
