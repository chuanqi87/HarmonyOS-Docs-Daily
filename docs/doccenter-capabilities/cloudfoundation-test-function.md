[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-test-function)

[]()[]()  
# 测试函数
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/LK9GBPCuTeW1VeIDM5-Qtg/note_3.0-zh-cn.png) 
 
下文以函数latest版本为例介绍测试方法。如果需要测试函数的已发布版本，可在已发布版本详情页面选择“函数代码”页签，参考方式二进行测试。
  

 
函数创建后可以在HarmonyOS 开发者中心测试函数的代码运行是否正常。进入测试界面有两种方式：
 

- 
方式一：函数列表中点击函数名称右侧“操作”列的“测试”，在右侧弹出的“测试函数”界面进行测试。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/WstAkAh0RB6SEhj9Uui-NA/zh-cn_image_0000002838484755.png)
  

- 
方式二：
  

- 
在函数列表中点击已创建的函数名称，进入函数详情页面。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/ItvKwAlwQ0Kfleb6Gw8LTQ/zh-cn_image_0000002810364828.png)
  

- 
选择“函数代码”页签，点击“测试函数”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/3fhXNC9mQJe9a8Ht4D0knw/zh-cn_image_0000002838524725.png)
  

- 
在右侧弹出的“测试函数”界面，使用默认测试事件、创建新测试事件或者使用已保存测试事件进行测试。
  

- 
使用默认测试事件：直接点击“测试”对函数进行测试。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/yhNvi_y_Qw6qtk3r3QZ9Pg/zh-cn_image_0000002810524824.png)
  

- 
创建新测试事件：如果需要设置调用函数的请求消息体，可按照如下步骤配置测试参数，并可保存为测试事件方便后续继续使用。
  

- 
在“事件”文本框中输入JSON格式的事件参数，点击“保存”。然后在“提示”弹出框中输入事件名称，配置完成后点击弹出框右下角的“确认”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/x_CBd515RTaZA8gg35yovg/note_3.0-zh-cn.png) 
 
“事件”文本框内输入的JSON对象，对应的是触发器的event事件格式，会透传给函数。
  

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/jp3SwQsmS4q9gq-W5SEN5w/zh-cn_image_0000002838484757.png)
  

- 
点击“测试”，函数处理事件并返回测试结果。
  

  

- 
使用已保存测试事件
  

- 
在“测试函数”界面，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/6HqQFj5kTG6_JuZFs3me4w/zh-cn_image_0000002810364830.png)展开已保存的测试事件列表，选择已配置的事件名称右侧的“加载”，然后点击“测试”，函数处理事件并返回测试结果。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/2ZJxPXrHRhe2OsCQL6pOow/zh-cn_image_0000002838524727.png)
  

- 
（可选）如果需要删除已添加的测试事件，可在测试事件列表中点击事件名称右侧的“删除”即可删除测试事件。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/7bped6aYQpOlztX8zCaAtw/zh-cn_image_0000002810524826.png)
  

  

  

- 
查看测试结果。
  

- 
执行结果：展示测试后获得的响应结果。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/MfvIAK0KRDq2Lu1Zl74h8g/zh-cn_image_0000002838484759.png)
  

- 
运行日志：展示函数运行过程中，通过logger API打印的日志，支持输出debug级别及以上日志（以下仅为日志输出示例）。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/64wHrbsATrqBfudmuCWM0A/zh-cn_image_0000002810364832.png)
  

- 
执行摘要：展示该次测试请求相关信息。
  

- 请求ID：该条测试请求的RequestID，在后台日志中体现为X-Trace-ID。

- 持续时间：函数执行的端到端时间。

- 执行版本：该次调用测试的具体函数版本。

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/ukkQa8bgTMeQjJBc8dPTng/zh-cn_image_0000002838524729.png)
  

  

- 
“代码输入类型”为“在线编辑”的函数，测试过程中，如果需要修改函数入口文件代码，可直接在“函数代码”页签的代码编辑器中修改，然后点击页面底部的“提交”。当界面提示更新函数成功时，则可以点击“测试函数”对更改后的代码进行测试。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/TFL8VsNKS4OavF8_NAkLjw/zh-cn_image_0000002810524828.png)
  
 “代码输入类型”为“.zip文件”的函数，测试过程中，如果需要修改函数代码文件，可在本地修改且打包完成后，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/203mvkpSRbaLfFP93aIv9Q/zh-cn_image_0000002838484761.png)重新上传函数部署包，然后点击页面底部的“提交”。当界面提示更新函数成功时，则可以点击“测试函数”对更改后的代码进行测试。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/4-LzmDC6QuKx-3md8Nu8nw/note_3.0-zh-cn.png) 
 
如果代码更新量比较大，需要调整函数内存配置，可点击“内存配置”下拉框进行调整，然后再上传函数部署包。
  

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/Gti4mptnSBOF1QoOmL5iGw/zh-cn_image_0000002810364834.png)
  

- 
函数测试无误后，可在“函数代码”页签点击“导出函数”导出函数部署包。导出包以“函数名称+函数版本.zip”格式命名，可查看函数结构和文件内容。
