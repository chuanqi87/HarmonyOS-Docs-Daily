[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/notification-kit-troubleshootin-0001)

[]()[]()  
# 应用通知点击跳转异常
 

[]()[]()
#### 问题现象

当用户点击应用推送的通知时，目标页面未能成功跳转，具体表现为：
 

- 无响应：点击通知后屏幕无任何反馈。

- 跳转异常：虽然页面跳转，但跳转到非预期的位置（如跳转首页而非目标详情页）。

 
 
[]()[]()
#### 定位过程


- 查看对应通知的实现原理，可结合消息内容和通知触发方式初步判断是本地通知（Notification）还是云侧推送通知（Push）。

- 由Notification实现的通知，可根据有无[notificationManager.publish](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-notificationmanager#notificationmanagerpublish)（发布通知）来确定。再检查构造的[NotificationRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest)对象是否有[Ability Kit（程序框架服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/abilitykit-overview)申请的[WantAgent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-wantagent)封装至通知消息中，为通知添加行为意图。同时检查WantAgent创建的[WantAgentInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-wantagent-wantagentinfo)信息是否正确。

- 由云侧Push实现的通知，可根据有无[获取Push Token](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-get-token)的行为（[pushService.getToken](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-pushservice#section562973524818)）来确定。再检查项目模块级别下的src/main/module.json5中的[skills标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#skills标签)配置是否正确，也可以查看是否有应用服务端调用Push Kit服务端的REST API推送的Request Body日志打印（关键词"payload"），并检查其中clickAction信息。

 
 
[]()[]()
#### 分析结论


- 场景一
[]()[]()应用通知是通过[Notification Kit（用户通知服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-kit)实现的，由于未配置WantAgent或创建WantAgentInfo信息不正确导致跳转异常。
 

- 场景二
[]()[]()应用通知是通过[Push Kit（推送服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-kit-guide)实现的，由于云侧推送的消息中[clickAction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param#section152462191216)中携带data字段和actionType字段设置不正确或在module.json5中的[skills标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#skills标签)配置不正确导致跳转异常。
 

 
 
[]()[]()
#### 修改建议


- 场景一
[]()[]()Notification本地消息实现点击跳转，详情请参考[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-with-wantagent#开发步骤)。
 

- 创建[WantAgentInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-wantagent-wantagentinfo)信息。

- 创建拉起[UIAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability)的WantAgent的WantAgentInfo信息。

- 创建发布[公共事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/common-event-overview)的WantAgent的WantAgentInfo信息。

 

- 调用[getWantAgent()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagentgetwantagent)方法进行创建WantAgent。

- 构造[NotificationRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest)对象，并发布WantAgent通知。

 

- 场景二
[]()[]()Push推送消息实现点击跳转，以进入应用内页并传递数据为例，详情请参考[点击消息进入应用内页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-send-alert#section8794131614597)。
 

- 在项目模块级别下的src/main/module.json5中设置待跳转Ability的[skills标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#skills标签)中的actions或uris值，两种方式如下：

- 在skills标签中新增一个独立的skill对象，配置actions参数用于点击消息进入应用内页。

- 在skills标签中新增一个独立的skill对象，配置uris参数用于点击消息进入应用内页（必须同时配置actions参数和uris参数，actions参数为空）。

 

- 应用服务端调用Push Kit服务端的REST API推送通知消息时，clickAction中携带data字段并设置actionType字段为1，详情请参考[请求体参数说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param#section418321011212)。

- 在待跳转页面（下以TestAbility为例）中接收消息中传递的data数据：

- [冷启动](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-intra-device-interaction#目标uiability冷启动)时进入[onCreate()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate)生命周期回调。

- [热启动](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-intra-device-interaction#目标uiability热启动)时进入[onNewWant()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant)生命周期回调。注意：onNewWant()方法仅在单例（singleton）模式下可用。
