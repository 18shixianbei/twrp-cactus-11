# TWRP 11 (3.7.0_11) for Redmi 6A (cactus)

在 MT6762、内核 4.9.190、A-only、无 DRM 的 Redmi 6A 上构建 TWRP 3.7.0_11。


## 设备树

`device/` 从官方 `TeamWin/android_device_xiaomi_cactus`（android-9.0）迁移，
改用 `vendor/twrp/config/common.mk` 体系，产品名 `twrp_cactus`。

内核参数（`0x40078000` / pagesize 2048 / header v1 / `Image.gz-dtb` /
`bootopt=64S3,32N2,64N2`）全部沿用原值。


## 已知风险

2. 4.9 内核对 Android 11 的完整支持没有官方保证。
3. 未在真机验证。
