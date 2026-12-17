[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-realtime-check)

[]()[]()  
# 代码实时检查及快速修复
 

[]()[]()
#### 实时检查

编辑器会实时地进行代码分析，如果输入的语法不符合编码规范，或者出现语义或语法错误，将在代码中突出显示错误或警告，将鼠标移动到错误代码处，会提示详细的错误信息。
 
 
[]()[]()
#### 代码快速修复

鸿蒙电脑DevEco Studio支持快速修复能力，辅助开发者快速修复ArkTS、C++代码或资源文件问题。
 
查看告警信息：点击编辑器底部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/eu73ufO0QLWquDhXW6bRhA/zh-cn_image_0000002820680979.png)图标，打开问题工具面板。双击对应告警信息，可以查看警告的具体位置及原因。
 
快速修复：将光标放在错误警告的位置，可在弹出的悬浮窗中查看问题描述和对应修复方式。单击更多操作可查看更多修复方法，或是当页面出现灯泡图标时，点击图标并根据相应建议，实现代码快速修复。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/FInu26OrRzGifCgCjZinqQ/zh-cn_image_0000002820720983.png)
 
 
[]()[]()
#### [h2]ArkTS代码快速修复使用演示

下面通过示例展示ArkTS代码中快速修复功能的使用方法。
 

- 光标悬浮在未引入的变量处，点击灯泡图标，在下拉菜单中选择Add import from XXX，完成导入语句补充。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/_gRId2F0T2W2GNAcu02k9g/zh-cn_image_0000002791841046.gif)
 

- 
光标悬浮在拼写错误的变量名处，点击灯泡图标，在下拉菜单中选择Change spelling to XXX，自动修复拼写错误。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/ZjGq10HrQge7tRfwwdVvQA/zh-cn_image_0000002820680981.gif)
 

 
 
[]()[]()
#### [h2].json5文件快速修复使用演示


- 在模块级build-profile.json5文件中，当输入错误的apiType时出现快速修复提示。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/T4WYqSSgRCqzavuJYQxvZA/zh-cn_image_0000002791841048.png)
 

- 
在工程级build-profile.json5文件中，当输入错误的compatibleSdkVersion版本时出现快速修复提示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/IBePLHaZQEGDriBCVjxkow/zh-cn_image_0000002791841044.png)
