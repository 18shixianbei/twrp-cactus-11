# TWRP 11 (3.7.0_11) for Redmi 6A (cactus)

在 MT6762、内核 4.9.190、A-only、无 DRM 的 Redmi 6A 上构建 TWRP 3.7.0_11。

## 为什么是 11

12.1 在这台 runner 上编不出来：AOSP 12.1 的 1061 个项目同步完只剩 5.5 GB，
`out/` 要 10 GB；`soong_build` 内存峰值 8-12 GB，而机器只有 7.8 GB + 3 GB swap，
三次都死在同一步被 SIGTERM。

AOSP 11 是 **791 个项目**，源码和 soong 峰值都小一截，是这台机器上现实可编的最新版本。

| 项 | 3.7.0_9 | **3.7.0_11** | 3.7.1_12 |
| --- | --- | --- | --- |
| 主题版本 | 5 | **5** | 6 |
| 旧 `gui/` 主题引擎 | 有 | **有** | 有 |
| fbdev 后端 | 有 | **有** | 有 |
| 项目数 | 较少 | **791** | 1061 |

主题版本是 5，和现有的 `TWRP-black-cactus.zip` **完全兼容，不用改**。

## 设备树

`device/` 从官方 `TeamWin/android_device_xiaomi_cactus`（android-9.0）迁移，
改用 `vendor/twrp/config/common.mk` 体系，产品名 `twrp_cactus`。

内核参数（`0x40078000` / pagesize 2048 / header v1 / `Image.gz-dtb` /
`bootopt=64S3,32N2,64N2`）全部沿用原值。

## 圆角卡片补丁

`twrp-scrolllist-cards.patch` 对 **android-11 分支**重新生成，7 个 hunk 全部命中。

## 已知风险

1. AOSP 11 在这台 7.8 GB 机器上仍然偏紧，但比 12.1 有希望得多。
2. 4.9 内核对 Android 11 的完整支持没有官方保证。
3. 未在真机验证。
