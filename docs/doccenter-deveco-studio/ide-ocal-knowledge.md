[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ocal-knowledge)

[]()[]()  
# 本地知识库配置
 

从DevEco Studio 6.0.0 Beta5开始，CodeGenie允许用户导入设计文档和代码等文件形成文档集，多个文档集组合成本地知识库。智能问答时，根据用户输入内容检索本地知识库以提升AI生成的能力。
 
[]()[]()
#### 操作步骤

 

- 点击File > Settings（macOS为DevEco Studio > Preferences/Settings） > CodeGenie > Knowledge > Docs，或在DevEco Studio右侧边栏点击CodeGenie（或输入快捷键Alt/Option+U） > @Add Context > Docs > Set Local Knowledge Base，进入配置页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/MbgvhTErRYSeaJFVX_XpUg/zh-cn_image_0000002793023706.png)
 



- 首次打开时，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/kWv-QrY6S_as_ePA53lJ8Q/zh-cn_image_0000002792863738.png)按钮，填写相关信息，创建文档集。



- Knowledge Base Path：知识库保存路径。在同一个路径下保存的文档集，会形成一个知识库。

- Document set name：文档集名称。

- Description：可选，文档集描述。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/6CA296m7RTiTkBrUHbreMA/zh-cn_image_0000002821823657.png)
 



- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/hvsY4-7HThCssS-F65w29Q/zh-cn_image_0000002793023702.png)按钮，添加文档集中的文件，添加成功的文件在下方展示。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/RzDt2GO1Qaymird-UHlk1g/note_3.0-zh-cn.png) 


- 支持的文件格式：txt、md、json、html、cpp、ets、ts、js。

- 单个文档集中文件个数：不超过1000个。

- 单个文件大小：不超过10M。

- 单个知识库中文档集个数：不超过20个。

- 单个知识库大小：不超过50M。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/IdtyzjcfT5ey6NYnx-1PoA/zh-cn_image_0000002821743647.png)
 



- 点击“OK”，完成本地知识库配置和同步，在DevEco Studio页面下方Storing document set可查看同步进度。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/y_IewtQ0S5OGy9jmlZNSEA/zh-cn_image_0000002821743651.png)
 



- 同步完成后，在对话框中输入@符号选择Docs ，或点击上方@Add Context > Docs ，选择需要的文档集。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/5h_b_NWkQ7SLqOVzO9j15g/zh-cn_image_0000002821823653.png)
 



- 选择代码文件进行问答，具体请参考[智能问答](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-harmonyos-ask)。
