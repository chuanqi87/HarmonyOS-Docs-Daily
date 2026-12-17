[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-47)

[]()[]()  
# 如何通过hdc命令关闭整个应用
 

可以通过以下命令结束应用：
 
```powershell
hdc shell aa force-stop <bundleName>
```
 
返回“force stop process successfully”，表示应用已成功结束。
 
示例如下：
 
```powershell
hdc shell aa force-stop com.example.myapplication
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/rxjMinKiQTWMdsdUcTA7uw/zh-cn_image_0000002654835777.png)
 
参考链接
 
[aa工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)
