[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-use)

[]()[]()  
# 自定义智能体（Agent）配置和调用
 

从DevEco Studio 6.0.1 Beta1开始，CodeGenie支持用户添加模型和自定义Agent，增强AI问答能力，提升AI辅助编程和分析能力。
 
从DevEco Studio 6.0.2 Release（6.0.2.646）开始，支持智能体切换模型和配置三方模型。
 
[]()[]()
#### Agent配置


- 可以通过如下两种方式进入Agent配置页面。



- 点击界面右上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/rGozj0IrTXCD3cohjXwtqQ/zh-cn_image_0000002793023144.png)按钮或者点击界面右上方Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/R4-vsFFeT0ax0F3lUG9DEA/zh-cn_image_0000002821823099.png)按钮，选择Agent。

- 在输入框左下角下拉框选择Create Agent。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/0hWuUQTAQlyKwzFwwUpSdQ/zh-cn_image_0000002793023152.png)
 



- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/hMhIc5tpR16rndHuALfpEg/zh-cn_image_0000002821823107.png)按钮，填写自定义Agent的相关信息。点击Add，将创建自定义Agent。



- Name：必填，自定义Agent的名称。

- Prompt Description：可选，自定义Agent的提示词。

- MCP Tools：可选，添加MCP工具，具体请参考[MCP配置](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-mcp)。

- Built-in Tools：可选，内置工具，包含File Manager、Terminal、Compile and Build、Web Rag、To Do、Skill、UI Verification，默认开启。 


 | 
工具名称
   | 
说明
  
  
 | 
File Manager
   | 
DevEco Studio 6.0.2 Beta1新增。开启后，支持读写本地的代码文件。
  
 
 | 
Terminal
   | 
DevEco Studio 6.0.2 Beta1新增。开启后，在CodeGenie对话框执行命令时可自动拉起Terminal终端。
  
 
 | 
Compile and Build
   | 
DevEco Studio 6.0.2 Beta1新增。开启后，支持编译与构建项目。
  
 
 | 
Web Rag
   | 
DevEco Studio 6.1.0 Beta2新增。开启后，支持在问答过程中检索鸿蒙相关的资料，提升答复准确性。
  
 
 | 
To Do
   | 
DevEco Studio 6.0.2 Release（6.0.2.646）新增。开启后，支持把一个复杂任务拆解成多步执行，帮助CodeGenie聚焦任务，避免遗忘任务，提升答复准确性。
  
 
 | 
Skill
   | 
DevEco Studio 6.1.0 Release（6.1.0.830）新增。开启后，支持在自定义智能体中使用配置的Skill。
  
 
 | 
UI Verification
   | 
26.0.0 Beta1新增。开启后，支持通过自然语言描述测试步骤，自动在HarmonyOS设备上执行UI操作并验证结果。
 
从26.0.0 Beta2版本开始，支持折叠、展开特性，适用于双折叠/阔折叠/三折叠的模拟器；以及支持动态效果分析（如视频是否正常播放、是否出现弹窗）。
  
  
 
 

- Select Model：必填，选择需要使用的模型，具体请参考[模型（Model）配置](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-model)。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/kAlMLKCaRIC4b_Dd784zcQ/zh-cn_image_0000002821743107.png)
 



- 在All Agents下展示所有智能体。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/r-cS7djMQUCd-1ZTuBHp7g/zh-cn_image_0000002821743105.png)
 



- 设置自动执行开关和白名单列表。



- Auto Run：DevEco Studio 6.0.2 Beta1新增，内置工具（命令行工具除外）和MCP工具被调用过程中，自动执行的开启开关。开启时，工具被调用可自动执行和输出内容；关闭时，工具被调用需开发者授权。默认关闭。

- AllowList：DevEco Studio 6.0.2 Beta1新增，白名单列表，开启Auto Run后，白名单中的命令同样会自动执行。点击Enter Command中输入命令，点击Add可将命令添加至白名单列表；点击命令后×，可将命令从白名单列表中删除。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/za22QNIrTzaHv23lP8xwxQ/zh-cn_image_0000002793023154.png)
 



- 选择自定义智能体后，开发者可以切换模型，包括内置模型/默认模型（deepseek-v4-flash、glm-5.2）和三方模型（如deepseek-v4-pro）。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/q6l95ZxlQE6oPMiRQ8XArg/zh-cn_image_0000002792863184.png)
 



- 点击置灰的三方模型会跳转到Service Provider配置界面（如deepseek-chat），填写API Key字段即可添加模型。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/cNDNu7mJR52JM3s7HNh-xA/zh-cn_image_0000002793023148.png)
 



 
 
[]()[]()
#### Agent调用


- Agent配置完成后，可以通过如下两种方式开启调用：



- 在对话区域输入"/"调出命令，选择自定义的Agent（如figma2code）。从DevEco Studio 6.1.0 Beta2开始不支持。

- 在输入框左下角HarmonyOS Ask处下拉框中选择自定义的Agent（如figma2code）。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/-tacUlpET32sA4yvKOhiqg/zh-cn_image_0000002821823093.png)
 



- 选择自定义Agent后，在右侧可以切换模型，默认使用配置Agent时添加的模型。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/-8guYKiHQF6ywPAwjk49lw/zh-cn_image_0000002821823097.png)
 



- 根据业务需要，进行智能问答、代码生成、代码智能解读等，CodeGenie将会调用自定义Agent和选择的模型生成内容。
