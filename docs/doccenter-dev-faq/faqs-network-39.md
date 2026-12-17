[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-39)

[]()[]()  
# 按照Axios三方库的下载安装步骤安装Axios，报错404如何解决
 

问题现象
 
按照Axios三方库的下载安装步骤安装Axios，执行命令npm install @ohos/axios --save报错，错误码为404。
 
解决措施
 
错误码404表示资源文件未找到。可能镜像环境配置错误或者OHPM代理配置错误。
 

- 打开DevEco中的终端命令窗口。

- 输入命令：


```powershell
ohpm config set registry https://repo.harmonyos.com/ohpm/
```
 



- 执行安装Axios三方库的命令：


```powershell
ohpm install @ohos/axios
```
 



 
OHPM代理配置可参考[配置OHPM代理](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-environment-config#section10372836765)
