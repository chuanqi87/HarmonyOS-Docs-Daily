[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-rules)

[]()[]()  
# 规则（Rules）配置
 

从DevEco Studio 6.0.2 Beta1开始，CodeGenie支持用户配置规则（Rules）。在自定义智能体模型下，智能问答时可生成更加符合Rules规范的代码。规则包括全局级别规则（Global Rules）和工程级别规则（Project Rules）。
 

- Global Rules：支持开发者自行导入规则文件（Custom rule），或使用默认规则（Default rule），或不使用规则（No rules）；规则与用户绑定，对当前用户下所有工程生效；支持添加多个自定义规则，添加后可选择是否生效。

- Project Rules：需开发者自行导入或创建规则；规则仅对当前工程有效；仅支持添加一个自定义规则，添加后即生效。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/dNLvYIx8RMi24Txje20rQA/note_3.0-zh-cn.png) 


- 规则文件：扩展名为.md的Markdown文件，.md文件中仅二级标题及以下的规则内容生效。

- 默认规则（Default rule）需联网使用，无网络或网络故障时用户可选择Custom rule或No rules。

 

 
[]()[]()
#### Global Rules配置


- 点击界面右上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/Wtr0KjUeTTKcj3XrW2j16Q/zh-cn_image_0000002838591755.png)按钮，或者点击界面右上方Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/2_v0tBGtQiGVuUoF5P95Qg/zh-cn_image_0000002838711771.png)按钮，选择Rules，进入配置页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/hin6sDUOQQmSDjTHq0pTAw/zh-cn_image_0000002810431840.png)
 



- 选择规则长度限制，包括Quality first、Token efficiency first，默认为Token efficiency first。DevEco Studio 6.1.0 Beta2版本新增。



- Quality first：生成代码时遵循更多规则，帮助AI获取更准确答复。

- Token efficiency first：生成代码时优先考虑Token长度，节省Token数量。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/f3-Qs55UQKy90MrxesMkXg/zh-cn_image_0000002838591749.png)
 



- 以有网络环境为例，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/Nulk8oowSe-tUFZMMjzCrA/zh-cn_image_0000002810591830.png)图标导入规则文件。无网络时操作界面可能存在差异，以实际为准。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/VuAOCjv1RbCD5Wmhq8dmWQ/zh-cn_image_0000002838711763.png)
 



- 选择和管理规则文件。Global Rules列表全量展示了默认规则（Default rule）、自定义规则（Custom rule）和无规则（No rules），当前仅支持选择其中一个规则。若选择No rules，则全局规则不生效。



- 将鼠标悬停在默认规则上，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/rJQp8iWsTQSaQdYW1rlqXQ/zh-cn_image_0000002810591828.png)编辑图标，开发者可查看具体规则内容。

- 将鼠标悬停在自定义规则上，会出现编辑和删除按钮，方便开发者管理自定义规则。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/BD-w7etTTTiV42wSPQalLQ/zh-cn_image_0000002838711761.png)
 



 
 
[]()[]()
#### Project Rules配置


- 点击界面右上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/gsAvQ2X9SSaR19aELl9PwQ/zh-cn_image_0000002810591834.png)按钮，或者点击界面右上方Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/CYc_hmVATr-NzeNfGgZW9A/zh-cn_image_0000002838711765.png)按钮，选择Rules，进入配置页面。

- 创建或导入Rule文件。



- 创建Rule文件方法：点击Create Rule，工程目录中会新增/.codegenie/project_rule.md文件，在project_rule.md文件中输入规则内容。

- 导入Rule文件方法：点击Import Rule，工程目录中会新增/.codegenie/project_rule.md文件，project_rule.md文件内容即为导入的规则文件内容。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/ozIFFeD9SvikRZbYm_q25g/zh-cn_image_0000002810591836.png)
 



- 管理规则文件。将鼠标悬停在工程文件上，会出现编辑和删除按钮，方便开发者管理工程规则文件。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/hJEeSUwtR6OjjBzuLi21tw/zh-cn_image_0000002838591753.png)
