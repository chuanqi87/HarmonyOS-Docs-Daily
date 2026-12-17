[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-test-function)

[]()[]()  
# 测试函数
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/nJN3OiuSRQCE0nAWccEWdA/note_3.0-zh-cn.png) 
 
下文以函数latest版本为例介绍测试方法。如果需要测试函数的已发布版本，可在已发布版本详情页面选择“函数代码”页签，参考方式二进行测试。
  

 
函数创建后可以在HarmonyOS 开发者中心测试函数的代码运行是否正常。进入测试界面有两种方式：
 

- 
方式一：函数列表中点击函数名称右侧“操作”列的“测试”，在右侧弹出的“测试函数”界面进行测试。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/uKh90YpASO2412KGOOaXtg/zh-cn_image_0000002806146288.png)
  

- 
方式二：
  

- 
在函数列表中点击已创建的函数名称，进入函数详情页面。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/5uAjWFrcRz2o-xFqYLUqDA/zh-cn_image_0000002834386047.png)
  

- 
选择“函数代码”页签，点击“测试函数”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/zLxNt5NbRLWUD1QMoqEyEA/zh-cn_image_0000002805986360.png)
  

- 
在右侧弹出的“测试函数”界面，使用默认测试事件、创建新测试事件或者使用已保存测试事件进行测试。
  

- 
使用默认测试事件：直接点击“测试”对函数进行测试。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/fAH3sutdQbuYfOHZf5yNgQ/zh-cn_image_0000002834466041.png)
  

- 
创建新测试事件：如果需要设置调用函数的请求消息体，可按照如下步骤配置测试参数，并可保存为测试事件方便后续继续使用。
  

- 
在“事件”文本框中输入JSON格式的事件参数，点击“保存”。然后在“提示”弹出框中输入事件名称，配置完成后点击弹出框右下角的“确认”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/s_VyDeIqRNaNPmM1vGKd9g/note_3.0-zh-cn.png) 
 
“事件”文本框内输入的JSON对象，对应的是触发器的event事件格式，会透传给函数。
  

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/RPFdZKuORZWZCI4q4RYOnQ/zh-cn_image_0000002806146290.png)
  

- 
点击“测试”，函数处理事件并返回测试结果。
  

  

- 
使用已保存测试事件
  

- 
在“测试函数”界面，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/sCRoKwsrS5-ImAj182TdSg/zh-cn_image_0000002834386049.png)展开已保存的测试事件列表，选择已配置的事件名称右侧的“加载”，然后点击“测试”，函数处理事件并返回测试结果。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/0cHJ67k8Sk2YJxt3JASNjA/zh-cn_image_0000002805986362.png)
  

- 
（可选）如果需要删除已添加的测试事件，可在测试事件列表中点击事件名称右侧的“删除”即可删除测试事件。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/iYlKC8w8QY2RLNfQ4XHFSg/zh-cn_image_0000002834466043.png)
  

  

  

- 
查看测试结果。
  

- 
执行结果：展示测试后获得的响应结果。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/T_WaUcmmSRiItdE7Py5Fgg/zh-cn_image_0000002806146292.png)
  

- 
运行日志：展示函数运行过程中，通过logger API打印的日志，支持输出debug级别及以上日志（以下仅为日志输出示例）。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/xOiYWe3xRuGxJSogB_kZqQ/zh-cn_image_0000002834386051.png)
  

- 
执行摘要：展示该次测试请求相关信息。
  

- 请求ID：该条测试请求的RequestID，在后台日志中体现为X-Trace-ID。

- 持续时间：函数执行的端到端时间。

- 执行版本：该次调用测试的具体函数版本。

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/DSw5uYujShiYIca7TwI8rw/zh-cn_image_0000002805986364.png)
  

  

- 
“代码输入类型”为“在线编辑”的函数，测试过程中，如果需要修改函数入口文件代码，可直接在“函数代码”页签的代码编辑器中修改，然后点击页面底部的“提交”。当界面提示更新函数成功时，则可以点击“测试函数”对更改后的代码进行测试。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/-Bs-KWjkQ0CWTHPkduKFRQ/zh-cn_image_0000002834466045.png)
  
 “代码输入类型”为“.zip文件”的函数，测试过程中，如果需要修改函数代码文件，可在本地修改且打包完成后，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/kr0QfXAgRRmIlPZcp1EDPA/zh-cn_image_0000002806146294.png)重新上传函数部署包，然后点击页面底部的“提交”。当界面提示更新函数成功时，则可以点击“测试函数”对更改后的代码进行测试。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/I2OeatkLSAOAtVVtiRjs5g/note_3.0-zh-cn.png) 
 
如果代码更新量比较大，需要调整函数内存配置，可点击“内存配置”下拉框进行调整，然后再上传函数部署包。
  

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/au5phWGkTwi-FAdemY-ZkA/zh-cn_image_0000002834386053.png)
  

- 
函数测试无误后，可在“函数代码”页签点击“导出函数”导出函数部署包。导出包以“函数名称+函数版本.zip”格式命名，可查看函数结构和文件内容。
