[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ut-generation)

[]()[]()  
# 单元测试用例生成
 

根据选中的ArkTS方法名称，CodeGenie支持自动生成对应单元测试用例，提升测试覆盖率。
 
[]()[]()
#### 使用约束


- 该功能最多支持解读30000字符以内的代码片段。

- ArkUI代码、生命周期函数、@Extend/@Styles/@Builder修饰的函数、private修饰的私有函数不支持生成单元测试用例。

- 单元测试用例生成时使用HarmonyOS Ask智能体。

 
 
[]()[]()
#### 操作步骤


- 点击页面右侧菜单栏CodeGenie图标，完成登录后，在ArkTS文档中，光标放置于方法名称上或框选完整的待测试方法代码块，右键选择CodeGenie > Generate UT，开始生成单元测试用例。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/wVPMO8luRri2aBubLs9sRw/zh-cn_image_0000002808886177.png)
 



- 在问答对话区生成单元测试用例后，点击Code Genie问答区中![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/eb3XiDI3SKGBspRqj_Q-zw/zh-cn_image_0000002808886173.png)可复制生成的代码，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/DUU-LRbnQBOXl00B-v6dvg/zh-cn_image_0000002779566516.png)将生成的代码插入到代码文件，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/fsmeEnz3TtSzFMMNAe7xCQ/zh-cn_image_0000002808886171.png)弹出文件另存为框，填写文件名称后点击OK按钮保存。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/w2yrLxHlRMqJPNqSLUATAw/zh-cn_image_0000002808766091.png)
 



- 生成的单元测试用例文件被保存在待测函数所在模块下的ohosTest/ets/test目录，目录结构和待测函数保持一致。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/fIKAyAWxQDWVxB28uRKasA/zh-cn_image_0000002808766093.png)
 



- 运行单元测试用例，具体请参考[运行测试用例](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-instrument-test#section14415226122419)。
