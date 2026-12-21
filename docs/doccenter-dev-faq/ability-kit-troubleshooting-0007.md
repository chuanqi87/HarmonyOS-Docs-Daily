[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/ability-kit-troubleshooting-0007)

[]()[]()  
# 第三方软件打开文件失败
 

[]()[]()
#### 问题现象

应用拉起第三方软件打开文件失败，提示暂无支持此类文件的应用。
 
 
[]()[]()
#### 定位过程


- 确认是否下载了可打开该文件类型的应用。

- 确认调用方文件配置是否正确。参考背景知识中uri和type类型的配置，进行判断，如果传入type，必须确保与uri的文件类型一致，否则会导致无法匹配到合适的应用。

 
 
[]()[]()
#### 分析结论


- 没下载可打开该文件类型的应用，导致打开文件失败。

- 调用方Want参数中的uri和type配置错误，导致无法打开第三方软件。

 
 
[]()[]()
#### 修改建议


- 下载可打开该文件类型的应用。

- 参考[调用方接入步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/file-processing-apps-startup#调用方接入步骤)配置Want的uri和type。
