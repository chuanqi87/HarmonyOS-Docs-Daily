[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-local-test)

[]()[]()  
# 本地测试（Local Test）
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/_AdreJX6Suak37WkuC-zDA/note_3.0-zh-cn.png) 

当前不支持测试C/C++方法及系统API。
 

 
[]()[]()
#### 创建Local Test测试用例


- 在工程目录下打开待测试模块（支持HAP、HAR、HSP模块）下的ets文件，将光标置于代码中任意位置，单击右键 > Show Context Actions > Create Local Test或快捷键Alt+Enter（macOS为Option+Enter） > Create Local Test创建测试类。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/DFZhsm1MQ9WKT0CmRDJN6Q/zh-cn_image_0000002821823575.png)
 



- 在弹出的Create Local Test窗口，输入或选择如下参数。



- Testing library：测试类型，默认为DECC-ArkTSUnit。

- ArkTS name：创建的测试文件名称，测试文件中包含了测试用例。测试文件名称要求在工程目录范围内具有唯一性，仅支持字母、数字、下划线（_）和点（.）。

- Destination package：测试文件存放的位置，建议存放在待测试模块的test目录下。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/XDdXApY5TL-LoP62HXsjCQ/zh-cn_image_0000002793023610.png)
 



- DevEco Studio在test目录下自动生成对应的测试类。在测试类中，DevEco Studio会生成对应方法的用例模板，具体测试代码需要开发者根据业务逻辑进行开发，具体请参考[单元测试框架](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/unittest-guidelines)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/1hnerF0vRCaukVmtUsraLA/note_3.0-zh-cn.png) 

您也可以手动在test文件夹下创建测试用例，手动创建后，需要在List.test.ets文件中添加创建的用例类。
 

 



 

 
 
[]()[]()
#### 运行Local Test测试用例

 
[]()[]()
#### [h2]运行模式

可以采用运行工程目录（test）、测试文件（如Index.test.ets）、测试套件（describe）、测试方法（it）的方式来执行Local Test，各级别测试执行入口如下。
  


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/wm65s7tDQzuf1lnJS4eMoQ/zh-cn_image_0000002793023616.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/AqsOWgVBR66ACam2JnAtCA/zh-cn_image_0000002793023630.png)
  
 
 | 
目录级
   | 
文件级
  
 
 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Igz_u1bmQuuzRD1g6D5PQw/zh-cn_image_0000002792863642.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/7uWA7wloSjSlgzF1izDHaQ/zh-cn_image_0000002821743579.png)
  
 
 | 
套件级
   | 
方法级
  
  
 
 
以文件级别为例，在工程目录中，选中文件，单击右键 > Run'测试文件名称'，执行测试。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/elLj37SKQZC6hGbWHK3H4g/zh-cn_image_0000002793023620.png)
 
也可以通过如下方式，执行Local Test：

- 在工具栏主菜单单击Run > Run'测试名称'。

- 在DevEco Studio的右上角，选择一项测试任务的配置，然后单击右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/5eZKf6orQOy9BSmKEuCZ7Q/zh-cn_image_0000002792863674.png)按钮，执行Local Test。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/9Lqp6e5oTfSJpQGgw5rJzQ/zh-cn_image_0000002821823563.png)
 

 
 
执行完测试任务后，查看测试结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/sGFlXOCwQbWQ3YTnfu5mhw/zh-cn_image_0000002792863660.png)
 
 
[]()[]()
#### [h2]调试模式

调试模式相比运行模式增加了断点管理功能。在断点命中时，可以选择单步执行、步入步出、进入下个断点等方式进行调试，另外可以使用线程堆栈可视化、变量和表达式可视化功能，快速定位问题。
 
以文件级别为例，在添加断点之后，在工程目录中，选中文件，单击右键 > Debug'测试文件名称'，以调试模式执行测试任务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/QpJXw1MnQGe5e2-ftNiaOg/zh-cn_image_0000002793023626.png)
 
在断点命中时，下方将出现Debug窗口。开发者可在该窗口中进行断点管理与基础调试能力的可视化操作，在断点命中时可查看当前线程的变量和堆栈信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Iz3IMbgeSp-f6DQ1UzYwfQ/zh-cn_image_0000002821743553.png)
 

 
断点命中时，在代码编辑器窗口单击右键，在弹出的菜单中将出现调试模式特有功能，如计算表达式、添加变量监视等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/xxGKUmtsTI-gkOQrKcbUzA/zh-cn_image_0000002821743581.png)
 
在跳出所有断点后，测试结束，与运行模式相同，在测试窗口查看测试结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/_NbUBWWbRJaSRatY32jIlw/zh-cn_image_0000002793023604.png)
 
 
[]()[]()
#### [h2]覆盖率统计模式

在LocalTest运行的基础上支持代码覆盖率统计，当前仅支持ArkTS工程。
 
开发者可以自定义参与覆盖率测试的本地文件或远程源码har包，具体配置方法请参考[配置覆盖率过滤文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ui-test#section13756446154)。
 
如前所述，覆盖率统计模式也有多级别入口，以文件级别为例，有两种方式启动测试：
 

- 方式一：在工程目录中，选中文件，单击右键 > Run '测试文件名称' with Coverage，以覆盖率统计模式执行测试任务。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/z7AjbcIcRkiK18MUE-_PAw/zh-cn_image_0000002821743585.png)
 

 

 

- 方式二：在DevEco Studio的右上角，选择测试任务，然后单击右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/Bq2xd874RJiYs7M6_AmLFw/zh-cn_image_0000002821823577.png)按钮，执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/yOjqBgtWTHS4VPblEbZtoQ/zh-cn_image_0000002792863670.png)
 

 
启动测试后，进行编译构建，底部将出现Cover窗口，构建结束后自动拉起Cover窗口，测试任务结束后，窗口中会打印测试报告的路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/6sBfy5ziQBeLHbsgKIB6_w/zh-cn_image_0000002821823561.png)
 

 
点击链接可打开报告，查看代码覆盖率详情，关于覆盖率的计算方式请参考[查看覆盖率报告](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ui-test#section10394362109)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/BUpYUCIWQfGLLmP7RzpvfA/zh-cn_image_0000002793023622.png)
 
在Cover窗口中，单击rerun按钮可以按照之前的设置，重新执行覆盖率用例。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/StgJ9Y6ERWuY3vH2wPYVHA/zh-cn_image_0000002792863676.png)
 
 
[]()[]()
#### （可选）自定义测试用例运行任务

默认情况下，测试用例可直接运行。如果需要自定义测试用例运行任务，可通过如下方法进行设置。
 

- 在工具栏主菜单单击Run>Edit Configurations，进入Run/Debug Configurations界面。

- 在Run/Debug Configurations界面，单击+按钮，在弹出的下拉菜单中，单击Local Test。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/xG5JRRhZQxqIj1a2Xn5Icw/zh-cn_image_0000002821743547.png)
 



- 根据实际情况，配置Local Test的运行参数。 然后单击OK，完成配置。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/yR-RiPsTTcu5A4OIrzv2GQ/zh-cn_image_0000002821823567.png)
 



 
 
[]()[]()
#### 使用命令行执行测试

通过命令行方式执行Local Test，在工程根目录下执行命令：
```bash
hvigorw test -p module={moduleName} -p coverage={true | false} -p scope={suiteName}#{methodName} -p patch={patchPath}
```
 

- module：执行测试的模块。缺省默认是执行所有模块的用例。

- coverage：是否生成覆盖率报告，缺省默认是true，在<module-path>/.test/default/outputs/test/reports路径下生成两份报告，一份是html格式（index.html），一份是json格式（coverageReport.json），具体参考[查看覆盖率报告](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ui-test#section10394362109)。

- scope：格式为{suiteName}#{methodName}或{suiteName}，分别表示测试用例级别或测试套件级别的测试，缺省默认是执行当前模块的所有用例。

- patch：可选参数，指定代码补丁文件路径，用于统计增量代码覆盖率。仅支持绝对路径，后缀必须为.patch或.diff，可以通过git diff等命令生成。从26.0.0版本开始支持。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/QAr_4gr3RU-bA06OHnglBg/note_3.0-zh-cn.png) 


- 多个module和scope之间用英文逗号隔开。

- 暂不支持在Linux上执行该命令。

 

 
 
测试结果文件：<module-path>/.test/default/intermediates/test/coverage_data/test_result.txt
