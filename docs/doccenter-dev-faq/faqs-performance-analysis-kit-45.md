[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-45)

[]()[]()  
# 如何通过hdc命令拉起指定的UIAbility
 

使用命令拉起指定UIAbility：
 
```powershell
hdc shell aa start -a <UIAbility Name> -b <Bundle Name>
```
 
启动成功时，返回"start ability successfully."，启动失败时，返回"error: failed to start ability"，同时会包含相应的失败信息。
 
示例如下：
 
```powershell
hdc shell aa start -a EntryAbility -b com.example.myapplication
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/WayBDQbmT5ynNPAUFDJS6Q/zh-cn_image_0000002624636362.png)
 
参考链接
 
[aa工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)
