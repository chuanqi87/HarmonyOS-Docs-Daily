[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-72)

[]()[]()  
# hdc无法安装包
 

问题现象
 

- hdc list targets只显示一台手机连接，但执行hdc install安装命令还是报错：[Fail]ExecuteCommand need connect-key? please confirm a device by help info。

- 安装命令报错：code:9568xxx error: ...。

 
可能原因
 

- 设备未正常识别。

- bm命令返回错误信息。

 
解决措施
 

- 可参考常见问题[设备无法识别](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#设备无法识别)解决，hdc list targets可正常识别设备后再进行安装包操作。

- bm工具侧问题可参考[bm工具错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool#bm工具错误码)分析定位。
