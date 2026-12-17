[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-state)

[]()[]()  
# 查看ArkUI状态变量
 

从DevEco Studio 6.0.2 Beta1版本开始，支持在调试时查看ArkUI状态变量的实时变化情况。
 
在调试窗口中，点击Layout Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/suiIroFcRIa5FnA8w-Iorg/zh-cn_image_0000002808766215.png)，勾选ArkUI State，打开ArkUI状态变量面板。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/dbb-jhK2TZqHVnUKuFTdOQ/zh-cn_image_0000002808886299.png)
 
状态变量面板分为总览（Summary）和当前值（Current Value）两个子面板：
 

- 总览面板显示了当前应用运行时，状态变量更新的总体情况，包含了状态变量的名称、更新次数、装饰器类型、所属组件、所属类、当前值。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/2OtzTnf4Ts6U5WOYZFj73A/zh-cn_image_0000002808766221.png)
 

- 当前值面板记录了状态变量实时变化的数据，包含了状态变量的更新时间、名称、所属组件、所属类、装饰器类型、当前值、影响的组件数量。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/nCcQpPs3RzWjCWeCKh54WQ/zh-cn_image_0000002808886295.png)当点击右侧的箭头时，新弹出的面板将显示当前选中状态变量影响的组件列表，包含影响组件的组件名、组件ID、是否为自定义组件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/VXL3LL4ES_qEY8kJhPeGRw/zh-cn_image_0000002808886297.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/wNRde2KRSmerBUVRADkO-w/note_3.0-zh-cn.png) 


- 打开状态变量面板后才会开始监听状态变量的更新，因此，无法查看面板打开前状态变量的更新情况。

- 同一次调试过程中，关闭状态变量面板不会清空之前的数据，当前值面板最多展示1000条数据，超过限制后，仅展示最新的1000条数据。
