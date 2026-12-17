[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hwasan)

[]()[]()  
# 使用HWASan检测内存错误
 

HWASan（Hardware-Assisted Address Sanitizer）是一款类似于[ASan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)的内存错误检测工具。与ASan相比，HWASan使用的内存减少很多，因而更适合用于整个系统的清理。关于HWASan的检测原理请参考[HWASan检测原理](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section187526511146)。
 
在适配过程中，若遇到应用崩溃等问题，可参考[适配常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-faq)。
 
[]()[]()
#### 使用约束


- HWASan检测仅适用于AArch64架构的硬件。

- ASan、TSan、UBSan、HWASan不能同时开启，四个只能开启其中一个。

 
 
[]()[]()
#### 开启HWASan

 
[]()[]()
#### [h2]方式一


- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/VxGyDt_zTq6miKgVRU_g6Q/zh-cn_image_0000002791841126.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/yjBf1nkZS9yszefm6rzaMQ/zh-cn_image_0000002792001098.png)按钮打开配置界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/qegoS2mvQGGPryAA-Mvqkg/zh-cn_image_0000002791841124.png)
 

- 在配置界面点击故障分析，勾选硬件辅助地址检测。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/4X40QnY8T7u8BKwW0594aw/zh-cn_image_0000002791841128.png)
 

 
 
[]()[]()
#### [h2]方式二


- 修改工程目录下的AppScope/app.json5文件，添加HWASan配置开关。
```json5
"hwasanEnabled": true
```
 

- 在需要开启HWASan的模块级build-profile.json5中，添加构建参数开启HWASan检测插桩。
```json5
"buildOption": {
  "externalNativeOptions": {
    "arguments": ["-DOHOS_ENABLE_HWASAN=ON"]
  }
}
```
 

 
 
[]()[]()
#### 使用HWASan


- 运行或调试当前应用。

- 当程序出现内存错误时，弹出HWASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。日志中各字段的说明请参考[HWASan日志规格](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/address-sanitizer-guidelines#hwasan日志规格)，异常检测类型请参考[HWASan异常检测类型](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-hwasan-detection#section207321025115510)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/zBqbYZvLQYyYl4_HdM41PQ/zh-cn_image_0000002820681057.png)
