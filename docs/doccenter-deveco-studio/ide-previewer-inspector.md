[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-inspector)

[]()[]()  
# Inspector双向预览
 

DevEco Studio提供HarmonyOS应用/元服务的UI预览界面与源代码文件间的双向预览功能，支持ets文件与预览器界面的双向预览。使用双向预览功能时，需要在预览器界面单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/R_t9jSwiQrGKeNgIFCnyAg/zh-cn_image_0000002810431442.png)图标打开双向预览功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/YvD-6R-6Qt62DNZa51-v6g/note_3.0-zh-cn.png) 

不支持服务卡片的双向预览功能。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/M5lzOz-2TQqlxQexcrvSuQ/zh-cn_image_0000002838591357.png)
 
开启双向预览功能后，支持代码编辑器、UI界面和组件树三者之间的联动：

- 选中预览器UI界面中的组件，则组件树上对应的组件将被选中，同时代码编辑器中的布局文件中对应的代码块高亮显示。

- 选中布局文件中的代码块，则在UI界面会高亮显示，组件树上的组件节点也会呈现被选中的状态。

- 选中组件树中的组件，则对应的代码块和UI界面也会高亮显示。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/ttNOJ7UuTiOUSYUHU__Uzw/zh-cn_image_0000002838591353.png)
 

 
在预览界面还可以通过组件的属性面板修改属性或样式，修改后，预览器会自动同步到代码编辑器中修改源码，并实时刷新UI界面；同样的，在代码编辑器中修改源码，也会实时刷新UI界面，并更新组件树信息及组件属性。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/bf6U0aVERZODTNR4FYJgJw/note_3.0-zh-cn.png) 


- 如果组件有做数据绑定，则其属性不支持在属性面板修改。

- 如果界面有使用动画效果或者带动画效果组件，则其属性不支持在属性面板修改。

- 多设备预览时，不支持双向预览。
