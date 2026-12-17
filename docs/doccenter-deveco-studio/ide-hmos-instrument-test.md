[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-instrument-test)

[]()[]()  
# 仪器测试（Instrument Test）
 

鸿蒙电脑DevEco Studio支持应用/元服务测试框架，提供测试用例执行能力，提供用例编写基础接口，输出测试结果，支持用户开发简洁易用的自动化测试脚本，支持代码覆盖率统计。当前支持Instrument Test，测试用例存放在ohosTest测试目录下，需要运行在设备上。Instrument Test支持ArkTS/JS语言。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/Vfhw-B43RNiox1R2cOfZlg/note_3.0-zh-cn.png) 

覆盖率测试不支持开启混淆。
 

 
[]()[]()
#### 创建ArkTS测试用例


- 手动在ohosTest > ets > test文件夹下创建测试文件，文件名以.test.ets结尾，具体测试代码需要开发者根据业务逻辑进行开发，具体请参考[自动化测试框架使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/arkxtest-guidelines)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/K6gaU3_dQYW1jB_b1G0veg/zh-cn_image_0000002798591350.jpg)
 

- 在List.test.ets文件中添加创建的用例类，例如用例类abilityTest。
```ts
import abilityTest from './Ability.test';

export default function testsuite() {
  abilityTest();
}
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/sd03OvRwQRG5JGMTznFR-g/note_3.0-zh-cn.png) 


- 手动创建的工程或历史工程，ohosTest > ets > test文件夹下所有文件的文件名必须以.test.ets结尾。

- 测试文件名称应保持唯一性，并且不能使用逗号、横线、空格以及\ / : * ? “”< > | （）&等特殊字符。

- 首次在HarmonyOS设备上运行UI测试框架需要使用命令“hdc -n shell param set persist.ace.testmode.enabled 1”使能UITest测试能力。

 

 

 
 
[]()[]()
#### 运行测试用例

 
[]()[]()
#### [h2]运行模式

使用DevEco Studio运行测试用例前，需要将设备与电脑进行连接，将工程编译成带签名信息的HAP，再安装到真机设备上运行，具体请参考[应用/元服务运行](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-run-device)。
 
可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来运行测试用例：
 

- 在工程目录中，单击右键 > 运行 '测试文件名称'，执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/r4xi2InPRBu6uxzrp2bVnA/zh-cn_image_0000002827191171.png)
 

- 打开测试文件，单击测试套件左侧按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/8sSiBvULQY-X-i6brvtX1g/zh-cn_image_0000002798751244.png)
 

- 如果要根据自定义的配置执行Instrument Test，在[创建测试用例运行任务](#section1631610401035)后，点击DevEco Studio的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/VYVGF0gaROS3J3yb3yhhrw/zh-cn_image_0000002798751262.jpg)图标选择测试任务，然后单击右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/RCxeF3YtRoyTO5I9TiNhNA/zh-cn_image_0000002798751268.jpg)按钮执行Instrument Test。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/bdZZeFMLTQSnJ9u788WAOg/zh-cn_image_0000002827031237.png)
 

 
执行完测试任务后，查看测试结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/Qs-JFn9mQ561rPj-VT8GPg/zh-cn_image_0000002798751242.png)
 
 
[]()[]()
#### [h2]调试模式

调试模式相比运行模式增加了断点管理功能。在断点命中时，可以选择单步执行、步入步出、进入下个断点等方式进行调试，另外可以使用线程堆栈可视化、变量和表达式可视化功能，快速定位问题。
 
以文件级别为例，在添加断点之后，有两种方式启动测试：
 

- 方式一：在工程目录中，选中文件，单击右键 > 调试 '测试文件名称'，以调试模式执行测试任务。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/uSDLAHCdTWyBYH1Kc4MPxg/zh-cn_image_0000002798591324.png)
 

- 方式二：点击右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/riBh_8nGTwaOYNi2bBlCgg/zh-cn_image_0000002798591352.png)图标执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/ikTO-HZSTRS0cRdlo-iU3Q/zh-cn_image_0000002827031215.png)
 

 
在断点命中时，下方将出现调试器窗口。开发者可在该窗口中进行断点管理与基础调试能力的可视化操作，在断点命中时可查看当前线程的变量和堆栈信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/nMnkCnYvSrOsoWmc7xETtA/zh-cn_image_0000002827031213.jpg)
 
断点命中时，在调试窗口中将出现调试模式特有功能，如计算表达式、添加变量监视等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/XXYdUjUgREWxjaoBx1_91g/zh-cn_image_0000002827031231.jpg)
 
在跳出所有断点后，测试结束，与运行模式相同，在测试窗口查看测试结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/6N_tc9PMQJqJgvAzlC863Q/zh-cn_image_0000002827191175.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/jq574mQmQAuzFl6R4qK9MQ/note_3.0-zh-cn.png) 

DevEco Studio支持设置调试代码类型，具体请参考[设置调试代码类型](#section386512457406)。
 

 
 
[]()[]()
#### [h2]覆盖率统计模式

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/r8G50qZIR4207ACjCPflKw/note_3.0-zh-cn.png) 

源码文件的命名不可为“test.ets”、“xx.test.ets”、“test.ts”和“xx.test.ts”，该命名的文件不会生成报告。
 

 
在Instrument Test运行的基础上支持代码覆盖率统计。
 
可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来启动代码覆盖率的统计。
 
以文件级别为例，有两种方式启动测试：
 

- 方式一：在工程目录中，选中文件，单击右键 > 使用覆盖率运行 '测试文件名称' ，执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/HK7QwDiPQ7WA-p-mvmHkWg/zh-cn_image_0000002798751246.png)
 

- 方式二：点击右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/52mXbQQ8Q3W5vCpEZNLqpA/zh-cn_image_0000002827031241.jpg)图标执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/hHXhU3AjSZC6bcUBoAi9WQ/zh-cn_image_0000002827031229.png)
 

 
启动测试后，进行编译构建，构建结束后自动拉起测试窗口，测试任务结束后，窗口中会打印测试报告的路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/G6GeQRBHSC69saYcMhmCJA/zh-cn_image_0000002827191191.png)
 
在本地找到报告后鼠标右键快速查看，打开报告，查看ArkTS代码覆盖率详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/daBYQVKjQr6FWhn_mlKt3Q/zh-cn_image_0000002798751252.png)
 
 
[]()[]()
#### （可选）自定义测试用例运行任务

默认情况下，测试用例可直接运行，如果需要自定义测试用例运行任务，可通过如下方法进行设置。
 

- 点击编辑器顶部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/wmhwY7Q0Qc-uAdL40gMTmg/zh-cn_image_0000002827191165.jpg)图标，选择管理配置进入配置管理界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/soST6vANS2-UkUE8MCvRHw/zh-cn_image_0000002827191185.png)
 

- 在管理配置界面，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/nVmyMo2UQfSoP6oiSrXowg/zh-cn_image_0000002827191169.jpg)按钮，在弹出的下拉菜单中，点击Test，输入名称后点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/8Lu-OBvDQLGaeJR_SaTvkg/zh-cn_image_0000002827191179.png)图标打开配置面板。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Z9QB8Ga9S86lIOq4493S4A/zh-cn_image_0000002827191173.jpg)
 

- 根据实际情况，配置Instrument Test的运行参数。

- 如果模块依赖共享包，请提前设置HAP安装方式，勾选保留应用数据，则表示采用覆盖安装方式，保留应用/元服务缓存数据。

- 如果工程中HAP/HSP模块直接依赖其他HSP模块（如entry模块依赖HSP模块）或间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在测试阶段需要同时安装模块包及其所有依赖模块的包到设备中。此时，可以勾选自动依赖，测试时会自动将所有依赖的模块都安装到设备上。该选项默认勾选。

- 如果不涉及UI测试，勾选Only OhosTest Package，则只会推送OhosTest测试包到设备上，不会推送HAP/HSP包，可以缩短推包时间。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/Ri0BIUiRSVWtE37hrFuZCQ/zh-cn_image_0000002798751250.png)
 

 
 
[]()[]()
#### [h2]使用过滤条件筛选待运行的测试用例


- 在用例编写时，通过配置it的第二个入参，为每个用例添加过滤参数。此参数用于为测试用例添加标注，不添加则参数默认为0表示未被标注。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/iDJwigkORte7LoDnPf6rMA/zh-cn_image_0000002827191167.png)
 

- 打开运行/调试配置窗口，在Test Args输入框中添加测试参数。例如将测试参数配置为level=1; size=medium。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/u52LDdGwSpqY1rCBR2B8sg/zh-cn_image_0000002798591338.png)
 
 

表1 参数规则参考
 | 
Key
   | 
含义说明
   | 
Value取值范围
  
  
 | 
level
   | 
用例级别
   | 
"0","1","2","3","4", 例如：-s level 1
  
 
 | 
size
   | 
用例粒度
   | 
"small","medium","large", 例如：-s size small
  
 
 | 
testType
   | 
用例测试类型
   | 
"function","performance","power","reliability","security","global","compatibility","user","standard","safety","resilience", 例如：-s testType function
  
  
 
 
 

- 完成以上配置后，在运行此项配置对应的测试任务时，只运行过滤后的测试用例。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/fie2xeoHRgKvcCoPUZAHbw/zh-cn_image_0000002798751240.png)
 

 
 
[]()[]()
#### [h2]设置调试代码类型

打开测试配置窗口，点击调试器页签，设置调试类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/qY9AbpSHRTq_58e1xyY6kg/zh-cn_image_0000002798751248.png)
 
调试类型默认为Detect Automatically，关于各调试类型的说明如下表所示：
  


 | 
调试类型
   | 
调试代码
  
  
 | 
Detect Automatically
   | 
新建工程默认调试器选项。根据工程模块及其依赖的模块涉及的编程语言，自动启动对应的调试器。
  
 
 | 
ArkTS/JS
   | 

- 调试ArkTS代码

- 调试JS代码

  
 
 | 
Native
   | 
仅调试C/C++代码
  
 
 | 
Dual(ArkTS/JS + Native)
   | 
调试C/C++工程的ArkTS/JS和C/C++代码
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/cyF2M9QpSj-9EqTsWjqcSA/note_3.0-zh-cn.png) 

调试C++代码时，当前模块及所有依赖的HSP模块的[Address Sanitizer配置](#section8352185341915)要保持一致，若不一致，可能无法进入C++代码的断点处。
 

 
 
[]()[]()
#### [h2]ASan检测

Instrument Test针对C/C++方法提供ASan检测能力，关于ASan的介绍请参考[ASan检测](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)，当前不支持JS语言。
 

- 在运行/调试配置窗口，选择对应的Instrument Test，点击诊断页签，勾选Address Sanitizer选项，勾选后，测试包和源码包均开启ASan能力。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/dR4Ik79LQU6LtKSuwiXlyg/zh-cn_image_0000002798591344.png)
 

- 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/_ZTc5kBoRuqmhmx93aJLWA/zh-cn_image_0000002827191177.png)
 

- 运行测试用例。

- 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/ipYzQNGcQ7aZACB95a6NIA/zh-cn_image_0000002827191195.png)
