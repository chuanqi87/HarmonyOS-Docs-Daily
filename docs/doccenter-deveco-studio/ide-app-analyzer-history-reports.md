[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-history-reports)

[]()[]()  
# 管理体检报告
 

AppAnalyzer支持查看、导出、导入体检报告，具体如下。
 
[]()[]()
#### 查看报告

 
[]()[]()
#### [h2]DevEco Studio 6.0.1 Beta1及以上版本


- 在DevEco Studio中，点击菜单栏Tools > AppAnalyzer，弹出AppAnalyzer页面。

- 点击底部History按钮，可查看体检报告卡片，点击卡片可跳转至详细的体检报告。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/Uy6sFo8SRZSKr7lvG1G_AA/zh-cn_image_0000002793023294.png)
 

 
 
[]()[]()
#### [h2]DevEco Studio 6.0.1 Beta1以下版本


- 在DevEco Studio中，点击菜单栏Tools > AppAnalyzer，弹出AppAnalyzer页面。

- 点击底部历史记录按钮，可查看最近15次的体检报告记录，点击时间戳可跳转至详细的体检报告。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/SKLDf4NKRCu9Oybjft2Rgg/zh-cn_image_0000002792863324.png)
 

 
 
[]()[]()
#### 导出报告

从DevEco Studio 6.1.0 Release版本开始，AppAnalyzer支持导出体检报告，以实现报告的共享。使用该功能，需要满足以下条件。
 

- 支持导出场景化体检、规则体检、上架前体检这三种体检方式的报告。

- 历史版本生成的体检报告不支持导出，仅DevEco Studio 6.1.0 Release及以上版本生成的体检报告才支持导出。

 
操作步骤如下：
 

- 点击AppAnalyzer底部的History按钮，选择符合条件的报告卡片进入报告页面，点击右上角的Export按钮，选择需要保存的路径，点击OK后，等待报告导出。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/lfkavlZcT0OIeYplj8GNKQ/zh-cn_image_0000002821743235.png)
 

- 报告导出成功后，在DevEco Studio右下角会弹框提示，点击View the report可打开报告保存的路径。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/VNJkllqqQGGWEQcQoXyloA/zh-cn_image_0000002792863328.png)
 

 
 
[]()[]()
#### 导入报告

从DevEco Studio 6.1.0 Release版本开始，如需查看他人的体检报告，可使用导入报告功能，需要满足以下条件。
 

- 支持导入场景化体检、规则体检、上架前体检这三种体检方式的报告。如需导入DevEco Testing的报告，请查看[导入DevEco Testing的检测报告进行诊断](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-testing)。

- 导入报告使用的DevEco Studio版本，要求不低于导出报告时使用的版本，仅校验版本号前两位，例如6.1.x.x导出的报告，可以在6.1.x.x及以上版本中导入。

 
操作步骤如下：
 

- 有两种方式导入报告：

- 方式一：从26.0.1版本开始，点击菜单栏Tools > AppAnalyzer，打开AppAnalyzer页面，点击Import Report，选择Analyzer Report，根据界面提示，确保即将导入的报告满足相关要求。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/K047gWgXTVqJzsbuTAhXvA/zh-cn_image_0000002818797416.png)
 

- 方式二：点击AppAnalyzer底部的History按钮，点击右上角的Import > Analyzer Report，根据界面提示，确保即将导入的报告满足相关要求。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/9CCENw9iSQaYMxN6-NIHMA/zh-cn_image_0000002846997101.png)
 

 

- 选择本地的体检报告zip文件，点击OK后，等待报告导入。导入成功后，AppAnalyzer会自动打开报告。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/pI0PWs5YR0C5BIhm-G6V3g/zh-cn_image_0000002792863326.png)
