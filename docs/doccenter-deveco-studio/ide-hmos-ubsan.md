[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-ubsan)

[]()[]()  
# 使用UBSan检测未定义行为
 

代码中出现未定义行为，最初可能不会产生任何问题，但是随着代码的复杂度提高，未定义行为可能造成程序崩溃或发生错误，检测出根源会变得更加困难。UBSan（Undefined Behavior Sanitizer）可以检测代码中出现的未定义行为，帮助用户清除未定义行为引起的运行时错误。
 
常见的未定义行为有：
 

- 除数为零。

- 使用未对齐的指针，或未对齐的引用。

- 浮点数转换导致的溢出。

- 访问空指针。

 
[]()[]()
#### 使用约束

ASan、TSan、UBSan、HWASan不能同时开启，四个只能开启其中一个。
 
 
[]()[]()
#### 开启UBSan

可通过以下两种方式开启UBSan。
 
 
[]()[]()
#### [h2]方式一


- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/rm1TOBZWRHGBR3rfWicBbA/zh-cn_image_0000002798751214.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/6MGVtuz0RIeqWnFnFGriZw/zh-cn_image_0000002827031187.png)按钮打开配置界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/t-DxbF45Qi6kkDCHrCOyAw/zh-cn_image_0000002827191143.png)
 

- 在配置界面点击故障分析，勾选未定义行为检测。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/7XwQ3G9zTROtCO-rtIz5IQ/zh-cn_image_0000002827191141.png)
 

 

 
 
[]()[]()
#### [h2]方式二


- 修改工程目录下的AppScope/app.json5文件，添加UBSan配置开关。
```screen
 "ubsanEnabled": true
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Pfvg-YNISyW-DrxGDkD-KQ/zh-cn_image_0000002798591298.png)
 

- 在需要开启UBSan的模块中，通过添加构建参数开启UBSan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
```screen
"arguments": "-DOHOS_ENABLE_UBSAN=ON"
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/NwYZAOCHRGmlyH91cGwsYA/zh-cn_image_0000002798751216.png)
 

 
 
[]()[]()
#### 使用UBSan


- 运行或调试当前应用。

- 当检测出未定义行为时，弹出UBSan log信息，点击信息中的链接即可跳转到未定义行为的代码处。日志中的异常检测类型请参考[UBSan异常检测类型](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ubsan-detection#section124211321406)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/pcOjqgptRUuEsj1lyAP1Tg/zh-cn_image_0000002827191145.png)
