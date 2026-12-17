[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ubsan)

[]()[]()  
# 使用UBSan检测未定义行为
 

代码中出现未定义行为，最初可能不会产生任何问题，但是随着代码的复杂度提高，未定义行为可能造成程序崩溃或发生错误，检测出根源会变得更加困难。UBSan（Undefined Behavior Sanitizer）可以检测代码中出现的未定义行为，帮助用户清除未定义行为引起的运行时错误。
 
常见的未定义行为有：
 

- 除数为零。

- 使用未对齐的指针，或未对齐的引用。

- 浮点数转换导致的溢出。

- 访问空指针。

 
该功能从DevEco Studio 5.1.0 Release版本开始支持。
 
[]()[]()
#### 使用约束

ASan、TSan、UBSan、HWASan不能同时开启，只能开启其中一个。
 
 
[]()[]()
#### 开启UBSan

可通过以下两种方式开启UBSan。
 
 
[]()[]()
#### [h2]方式一

点击Run > Edit Configurations > Diagnostics，勾选Undefined Behavior Sanitizer开启检测。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/qDqc2OJ4RhW3eVGIBAJjwg/zh-cn_image_0000002808886697.png)
 
 
[]()[]()
#### [h2]方式二

在需要开启UBSan的模块中，通过添加构建参数开启UBSan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
```json5
"arguments": "-DOHOS_ENABLE_UBSAN=ON"
```
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/rwO6Mlu9SbqbIkedexC5jQ/zh-cn_image_0000002808766617.png)
 
 
[]()[]()
#### 使用UBSan


- 运行或调试当前应用。

- 当检测出未定义行为时，弹出UBSan log信息，点击信息中的链接即可跳转到未定义行为的代码处。日志中的异常检测类型请参考[UBSan异常检测类型](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ubsan-detection#section124211321406)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/YnWpVuklRkChVlrsZ2jFaw/note_3.0-zh-cn.png) 

无论[编译模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-compilation-options-customizing-guide#section192461528194916)是debug或release，均有链接可直接跳转至源码。
 

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/GYih3_EwT525mMCemKRpyQ/zh-cn_image_0000002779567036.png)
