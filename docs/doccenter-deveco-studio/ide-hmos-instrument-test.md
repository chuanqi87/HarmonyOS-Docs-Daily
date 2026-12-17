[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-instrument-test)

[]()[]()  
# 仪器测试（Instrument Test）
 

鸿蒙电脑DevEco Studio支持应用/元服务测试框架，提供测试用例执行能力，提供用例编写基础接口，输出测试结果，支持用户开发简洁易用的自动化测试脚本，支持代码覆盖率统计。当前支持Instrument Test，测试用例存放在ohosTest测试目录下，需要运行在设备上。Instrument Test支持ArkTS/JS语言。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/z5MPsZUqSBisymCCH3eZUQ/note_3.0-zh-cn.png) 

覆盖率测试不支持开启混淆。
 

 
[]()[]()
#### 创建ArkTS测试用例


- 手动在ohosTest > ets > test文件夹下创建测试文件，文件名以.test.ets结尾，具体测试代码需要开发者根据业务逻辑进行开发，具体请参考[自动化测试框架使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/arkxtest-guidelines)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/977RTLjxTba71XZtqMHqoQ/zh-cn_image_0000002792001162.jpg)
 

- 在List.test.ets文件中添加创建的用例类，例如用例类abilityTest。
```ts
import abilityTest from './Ability.test';

export default function testsuite() {
  abilityTest();
}
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/jX-n7EdSQHmHDra9n84ycw/note_3.0-zh-cn.png) 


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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/fxFgNhVNRXaGUtxjFFcyug/zh-cn_image_0000002792001144.png)
 

- 打开测试文件，单击测试套件左侧按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Z8OII7JzSxuf9bJ6rtqI7w/zh-cn_image_0000002792001154.png)
 

- 如果要根据自定义的配置执行Instrument Test，在[创建测试用例运行任务](#section1631610401035)后，点击DevEco Studio的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/cNjcH0W5SAGhx0gVoU13gA/zh-cn_image_0000002820721117.jpg)图标选择测试任务，然后单击右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/5Llx4x_ETeCkvkB8EjSKRg/zh-cn_image_0000002820721129.jpg)按钮执行Instrument Test。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/gbpO0ZnjRf6m-ef9exK-8A/zh-cn_image_0000002792001148.png)
 

 
执行完测试任务后，查看测试结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/vRdjtkDSTsisMK0hiCgg3Q/zh-cn_image_0000002792001164.png)
 
 
[]()[]()
#### [h2]调试模式

调试模式相比运行模式增加了断点管理功能。在断点命中时，可以选择单步执行、步入步出、进入下个断点等方式进行调试，另外可以使用线程堆栈可视化、变量和表达式可视化功能，快速定位问题。
 
以文件级别为例，在添加断点之后，有两种方式启动测试：
 

- 方式一：在工程目录中，选中文件，单击右键 > 调试 '测试文件名称'，以调试模式执行测试任务。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/YrEaajGaSY62WUH0kncE5w/zh-cn_image_0000002791841180.png)
 

- 方式二：点击右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/vumyn1THROmDacS6RTXToA/zh-cn_image_0000002820681117.png)图标执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/1c2IkT7FR3SIIFNEoZV8cA/zh-cn_image_0000002792001150.png)
 

 
在断点命中时，下方将出现调试器窗口。开发者可在该窗口中进行断点管理与基础调试能力的可视化操作，在断点命中时可查看当前线程的变量和堆栈信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/V2kOwbCSQZuYhdYl59JziA/zh-cn_image_0000002820721123.jpg)
 
断点命中时，在调试窗口中将出现调试模式特有功能，如计算表达式、添加变量监视等。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/Xs2ApYDTRdGtED5IB0eQ7Q/zh-cn_image_0000002820721119.jpg)
 
在跳出所有断点后，测试结束，与运行模式相同，在测试窗口查看测试结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/FNGtarpJRGOzx66LiMZosQ/zh-cn_image_0000002820721111.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/veo-WfT4SWumY2jebD0Gsg/note_3.0-zh-cn.png) 

DevEco Studio支持设置调试代码类型，具体请参考[设置调试代码类型](#section386512457406)。
 

 
 
[]()[]()
#### [h2]覆盖率统计模式

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/DysK8RjoRfG6hsz-7_Fm_g/note_3.0-zh-cn.png) 

源码文件的命名不可为“test.ets”、“xx.test.ets”、“test.ts”和“xx.test.ts”，该命名的文件不会生成报告。
 

 
在Instrument Test运行的基础上支持代码覆盖率统计。
 
可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来启动代码覆盖率的统计。
 
以文件级别为例，有两种方式启动测试：
 

- 方式一：在工程目录中，选中文件，单击右键 > 使用覆盖率运行 '测试文件名称' ，执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/TtF-G53dQ02g4xtBd2qvsw/zh-cn_image_0000002820721121.png)
 

- 方式二：点击右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/0FzFrqD5Qz-JBDseZZKflA/zh-cn_image_0000002791841182.jpg)图标执行测试。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/s-QjudIURjqAs5LOZdBFhA/zh-cn_image_0000002791841168.png)
 

 
启动测试后，进行编译构建，构建结束后自动拉起测试窗口，测试任务结束后，窗口中会打印测试报告的路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/SEIRd2QvT82W36a9fZYI8g/zh-cn_image_0000002820681121.png)
 
在本地找到报告后鼠标右键快速查看，打开报告，查看ArkTS代码覆盖率详情。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/c6m3QV2XQ2qbIztd7Sllig/zh-cn_image_0000002820721109.png)
 
 
[]()[]()
#### （可选）自定义测试用例运行任务

默认情况下，测试用例可直接运行，如果需要自定义测试用例运行任务，可通过如下方法进行设置。
 

- 点击编辑器顶部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/H30A7dsGSgWRgnw2CvnUbw/zh-cn_image_0000002792001146.jpg)图标，选择管理配置进入配置管理界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/eBjqD2OTSqyyYidV3u0kOg/zh-cn_image_0000002820681103.png)
 

- 在管理配置界面，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/-McEoHNTRPe7E4KlWAyF6A/zh-cn_image_0000002820721113.jpg)按钮，在弹出的下拉菜单中，点击Test，输入名称后点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/D7WNUT7PQvSVUdIyLUHloA/zh-cn_image_0000002820721107.png)图标打开配置面板。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/L4q4qE4bRK-INUc3LcYnRg/zh-cn_image_0000002792001142.jpg)
 

- 根据实际情况，配置Instrument Test的运行参数。

- 如果模块依赖共享包，请提前设置HAP安装方式，勾选保留应用数据，则表示采用覆盖安装方式，保留应用/元服务缓存数据。

- 如果工程中HAP/HSP模块直接依赖其他HSP模块（如entry模块依赖HSP模块）或间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在测试阶段需要同时安装模块包及其所有依赖模块的包到设备中。此时，可以勾选自动依赖，测试时会自动将所有依赖的模块都安装到设备上。该选项默认勾选。

- 如果不涉及UI测试，勾选Only OhosTest Package，则只会推送OhosTest测试包到设备上，不会推送HAP/HSP包，可以缩短推包时间。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/K8tpDGkVSnSzPB0NG2Vu8w/zh-cn_image_0000002792001160.png)
 

 
 
[]()[]()
#### [h2]使用过滤条件筛选待运行的测试用例


- 在用例编写时，通过配置it的第二个入参，为每个用例添加过滤参数。此参数用于为测试用例添加标注，不添加则参数默认为0表示未被标注。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/MYcVAi4SRH6nqsn5H3oLwg/zh-cn_image_0000002792001156.png)
 

- 打开运行/调试配置窗口，在Test Args输入框中添加测试参数。例如将测试参数配置为level=1; size=medium。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/6_-xusIGQ5aBAyjvpAFoNg/zh-cn_image_0000002792001152.png)
 
 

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
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/JinTyFqqRzuo7I7Bioaj7g/zh-cn_image_0000002820721115.png)
 

 
 
[]()[]()
#### [h2]设置调试代码类型

打开测试配置窗口，点击调试器页签，设置调试类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/-mie8BPmT-ysIYJkg46JmQ/zh-cn_image_0000002791841186.png)
 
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
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/Jh9e13cDQlq8Vo4IuBbkfQ/note_3.0-zh-cn.png) 

调试C++代码时，当前模块及所有依赖的HSP模块的[Address Sanitizer配置](#section8352185341915)要保持一致，若不一致，可能无法进入C++代码的断点处。
 

 
 
[]()[]()
#### [h2]ASan检测

Instrument Test针对C/C++方法提供ASan检测能力，关于ASan的介绍请参考[ASan检测](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)，当前不支持JS语言。
 

- 在运行/调试配置窗口，选择对应的Instrument Test，点击诊断页签，勾选Address Sanitizer选项，勾选后，测试包和源码包均开启ASan能力。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/KLQN3WzrTeu29MIZ8gC0hg/zh-cn_image_0000002820681119.png)
 

- 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/_1GoUM9LRa-gqVw5yab2tw/zh-cn_image_0000002820721127.png)
 

- 运行测试用例。

- 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/g1Qx_mNITJWGF6bEU2OTLw/zh-cn_image_0000002820721131.png)
