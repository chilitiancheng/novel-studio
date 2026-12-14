# 真实剧院安卓包备份

当前新版包名 `io.paper.realtheatre.next`，与旧版 `io.paper.realtheatre.test` 并存。旧版存档留在旧版，新版不会自动迁移。

下载：GitHub Releases → android-20261214-2 → real-theatre-20261214-2.apk。

`releases/20261214-2/real-theatre-20261214-2.apk` 是完整已签名 APK；`manifest.json` 保存包体大小及 SHA256。工作流会校验并发布到 Releases。这里不保存任何明文私钥或密码。

## 恢复 APK

运行 `python android/restore.py`，在 `android/output/` 得到完整安装包。

## 签名备份

签名私钥、密码及其加密备份均不在公开仓库。作者会在对话中收到私密签名备份 ZIP，内含密钥和签名密码，务必在个人设备另存，勿公开提交。没有这份私密备份无法恢复同签名更新。

## 重新构建

需要 Python3、Node.js、Java21 和网络。使用本仓库最新的 `dist/play/real-theatre` 剧情和 `dist/app.js` 播放代码。主线构建不修改剧情、工作 ID 或章节 ID。

```sh
python android/build.py --keystore /private/real-theatre-next.jks --password-file /private/store-password.txt
```

保留包名和原签名，只增加 apktool.yml 的 versionCode 后重建，可覆盖更新此新版。工具不会替你创建替代密钥。构建缓存与私密材料不能提交仓库。

2026-12-14 第二版：versionCode 2026121402，包名与签名沿用第一版，可覆盖升级，保留第一版新版应用的存档；12 月 1 日旧版应用仍独立保留。两段视频均为包内 H.264/AAC，通过本地 Blob 加载，原始媒体文件不修改。
