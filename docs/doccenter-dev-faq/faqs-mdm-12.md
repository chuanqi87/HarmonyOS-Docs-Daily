[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-mdm-12)

[]()[]()  
# setEthernetConfig接口报错9201010如何解决
 

[]()[]()
#### 问题现象

调用networkManager.setEthernetConfig接口配置以太网时失败，日志输出：setEthernetConfig, failed. Code: 9201010, Message: Ethernet configuration failed.
 
 
[]()[]()
#### 背景知识

调用[networkManager.setEthernetConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-networkmanager#networkmanagersetethernetconfig23)接口可以设置以太网配置。错误码[9201010](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-enterprisedevicemanager#section9201010-以太网网络接口配置失败)表示以太网网络接口配置失败。
 
 
[]()[]()
#### 问题定位


- 查看日志输出，发现错误码为9201010。

- 查阅错误码[9201010](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-enterprisedevicemanager#section9201010-以太网网络接口配置失败)的官方说明，确认该错误码表示以太网配置失败。

- 检查当前设备的以太网网卡状态、传入的网卡名称以及配置参数是否正确。

 
 
[]()[]()
#### 分析结论

以太网配置失败，通常由以下原因导致：网卡未启用、网卡名输入错误或配置参数错误。
 
 
[]()[]()
#### 修改建议

检查网卡状态及配置参数
 

- 检查以太网设备是否已连接，且对应网卡是否已启用。

- 检查调用[networkManager.setEthernetConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-networkmanager#networkmanagersetethernetconfig23)接口时传入的网卡名称是否与实际设备网卡名称一致。

- 检查传入接口的配置参数是否正确。
