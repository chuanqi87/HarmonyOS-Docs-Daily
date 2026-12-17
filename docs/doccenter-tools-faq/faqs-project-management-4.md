[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-4)

[]()[]()  
# 打开历史工程，报错提示“Install failed FetchPackageInfo: hypium failed”
 

问题现象
 
在DevEco Studio打开历史工程，依赖安装不成功，报错信息为“Install failed FetchPackageInfo: hypium failed”。
 
解决措施
 
导致该问题的原因是包名使用错误。在工程级oh-package.json5中，将devDependencies字段下"hypium"修改为"@ohos/hypium"。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/1AKbBeEvQra69tMx7euNrQ/zh-cn_image_0000002654837735.png)
 
@ohos/hypium版本号可通过ohpm命令获取，在DevEco Studio中打开Terminal，输入ohpm info @ohos/hypium命令，输出结果中dist-tags下方即为版本号。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/R0UcvEYxT4-7Ly1--nbh7g/zh-cn_image_0000002624478424.png)
