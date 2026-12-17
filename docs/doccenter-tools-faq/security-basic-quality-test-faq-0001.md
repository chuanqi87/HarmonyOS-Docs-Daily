[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/security-basic-quality-test-faq-0001)

[]()[]()  
# DevEco Testing安全基础质量测试常见问题
 

Q：安全基础质量测试如何测试？有什么注意点？测试报告如何查看分析？
 
A：操作步骤如下：
 

- 进入DevEco Testing客户端，左侧菜单栏点击专项测试-[安全基础质量测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/other-test#section2492910181110)，选择设备（连接单台设备默认展示设备SN号，连接多台设备时可根据SN号选择执行设备），上传应用包，点击创建任务。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/8H6sHX0oRG6yNyNN6xkIxw/zh-cn_image_0000002762452344.png)
 
注意点：
 

- 支持多台设备同时执行，测试设备中根据SN号选择对应的设备，然后创建任务。

- 安装包支持hap、app、zip类型，多个hap包的应用可以直接使用app包或者打包成zip来执行安全测试。

- 系统版本支持HarmonyOS 5.0及以上版本。

 

- 执行完成，如果有检测不通过项，详细日志列点击查看，问题列表-问题描述中可以查看到具体报错信息。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/nINedYleRkuaExxHxnJ6TA/zh-cn_image_0000002791971131.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/_PxV6IBkTS-rFnkjQK8MCg/zh-cn_image_0000002791850909.png)
 

- 问题列表中修复指南列点击查看，可以跳转到对应文档，参考文档进行修改。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/snZgdeQkR5ykzhwHTi5ReA/zh-cn_image_0000002762612278.png)
 

 
Q：DevEco Testing的安全基础质量测试为什么需要选择应用包，不能选择已安装应用？
 
A：安全基础质量测试会对应用的组件安全、配置安全、通知、选择和同意、向第三方披露等规则进行测试，所以需要选择应用包。
 
Q：测试报告中“应用权限申请遵循最小化原则”测试结果不通过如何定位？
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/iWXf_mQqTP6RHErJFeUXJA/zh-cn_image_0000002791850911.png)
 
A：定位步骤如下：
 

- 查看问题描述中所列的异常权限：
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/qTXgw1hSQnGOrqUGgkCSVw/zh-cn_image_0000002762612280.png)
 

- 在[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中requestPermissions字段下面找到问题描述所列的权限，在[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permissions)中查找权限名称：确认是否支持、权限是否废弃、权限拼写是否有误。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/yuiP4In7Tk-JDePNaAeYqg/zh-cn_image_0000002791850913.png)
 

 
Q：测试报告中“应用所需权限必须在应用的配置文件中严格按照权限开发指导逐个声明”测试结果不通过如何定位？
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/-olcuRNJTeGy0OSJi2fe1A/zh-cn_image_0000002762452348.png)
 
A：定位步骤如下：
 

- 查看问题描述中报错原因（以下为举例）。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/P8JkkxTOQ22v2nB0Lya_Fg/zh-cn_image_0000002762612282.png)
 

- 在module.json5配置文件中查找该权限，因为ohos.permission.ACCESS_BLUETOOTH是UserGrant权限，所以usedScene是必填项，需要补充usedScene属性。参考文档[在配置文件中声明权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions#在配置文件中声明权限)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/rzMXcX4rRTCreOJiKsNyUA/zh-cn_image_0000002791850915.png)
 
权限类型确认可查看[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permissions)。
