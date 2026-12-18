[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)

[]()[]()  
# 使用ASan检测内存错误
 

为追求C/C++的极致性能，编译器和OS运行框架不会对内存操作进行安全检测。针对该场景，鸿蒙电脑DevEco Studio集成ASan（Address-Sanitizer）为开发者提供面向C/C++的地址越界检测能力，并通过FaultLog展示错误的堆栈详情及导致错误的代码行。关于ASan的检测原理请参考[ASan检测原理](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section159561141247)。
 
[]()[]()
#### 约束与限制


- 如果应用内的任一模块开启ASan，那么entry模块需同时开启ASan。如果entry模块未开启ASan，该应用在启动时将闪退，出现CPP Crash报错。

- ASan、TSan、UBSan、HWASan不能同时开启，只能开启其中一个。

 
 
[]()[]()
#### 开启ASan

可通过以下两种方式开启ASan。
 
 
[]()[]()
#### [h2]方式一


- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/5QkaJ2AsRr6YtXR8Uy9pmQ/zh-cn_image_0000002810327220.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/NVu8tiDnTD2Qxo20vFk-MA/zh-cn_image_0000002810327214.png)按钮打开配置界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/zLJXgOYCTc2NjmqKk5gb9w/zh-cn_image_0000002838367155.png)
 

- 在配置界面点击故障分析，勾选地址越界检测。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/I1TxIkB3SH66FTK0RyVyIg/zh-cn_image_0000002838447161.png)
 

- 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/UCUyS5iMRwK4HcZveNfvKw/zh-cn_image_0000002810167234.png)
 

 
 
[]()[]()
#### [h2]方式二


- 修改工程目录下AppScope/app.json5，添加ASan配置开关。
```screen
 "asanEnabled": true
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/dcuhTUr9Q1GtT8tn8Ru1Kg/zh-cn_image_0000002810167228.png)
 

- 设置模块级构建ASan插桩。
在需要开启ASan的模块中，通过添加构建参数开启ASan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
 
```screen
"arguments": "-DOHOS_ENABLE_ASAN=ON"
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/0YW_PdauRnCJblNT579thQ/zh-cn_image_0000002838447155.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/FL8vHnDVRyaH1WOVN0b_7g/note_3.0-zh-cn.png) 

该参数未配置不会报错，但是除包含malloc和free函数等少数内存错误外，出现其他需要插桩检测的内存错误时，ASan无法检测到错误。
 

 

 
 
[]()[]()
#### 配置参数（可选）

ASAN_OPTIONS用于在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等。ASAN_OPTIONS支持在app.json5中配置，也支持在运行/调试配置中配置。app.json5的优先级更高，即两种方式都配置后，以app.json5中的配置为准。关于ASAN_OPTIONS的配置方式和常用参数请参考[配置参数](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section1496994494018)。
 
 
[]()[]()
#### 使用ASan


- 运行或调试当前应用。

- 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。日志中各字段的说明请参考[ASan日志规格](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/address-sanitizer-guidelines#asan日志规格)，异常检测类型请参考[ASan异常检测类型](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section12508111110451)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/BMeXKbJtQnSHxcDqgFysNQ/zh-cn_image_0000002838367149.png)
