[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/account-kit-troubleshooting-0001)

[]()[]()  
# 华为账号一键登录问题定位
 

[]()[]()
#### 背景知识


- [LoginWithHuaweiIDButton（华为账号Button登录组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-huawei-id-button)：华为账号登录按钮组件，支持BUTTON和ICON两种样式。BUTTON样式为华为一键登录按钮样式，ICON样式为华为账号登录按钮样式。

- [华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)：华为账号一键登录常见问题及排查指引。

 
 
[]()[]()
#### 场景一：指纹证书校验失败报错1001500001

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

```txt
OnResult:514# NapiExecuteRequestCallback OnResult, errCode: 1001500001
```
 

- 如果遇到1001500001报错，原因是因为指纹证书校验失败，可能原因如下。client_id未配置或配置的值不正确。

- 应用的指纹证书未配置或配置错误。

- Debug安装包和Release安装包的签名存在差异。

 
 
[]()[]()
#### [h2]修改建议


- 检查module type为entry的模块下module.json5中的client_id是否配置或配置的值是否正确，请参考[配置Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-client-id)。

- 检查HarmonyOS开发者中心上应用的指纹证书，详情请见[配置公钥指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-fingerprint-0000002278002933)。

- 更新app.json5中的versionCode使本地缓存失效后再进行重试。

 
 
[]()[]()
#### 场景二：未申请scopes或permissions权限报错1001502014

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

当日志中有1001502014报错时表示应用未申请scopes或permissions权限。
 
```txt
Failed to request authorization.Code:1001502014,message:The app does not have the required scopes or permissions.no scope permission
```
 

- 需要开发者查看是否申请了scopes或permissions权限。

- 检查代码中权限范围申请authRequest.scopes是否准确。若仅仅接入华为账号一键登录而其中携带了其他权限标识如authRequest.scopes = ['quickLoginAnonymousPhone', 'phone']而未申请对应权限，也会造成此错误。

 
 
[]()[]()
#### [h2]修改建议


- 参考[申请scope权限](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-permissions)申请权限。

- 若只是接入华为账号一键登录，注意authRequest.scopes = ['quickLoginAnonymousPhone']即可。

 
 
[]()[]()
#### 场景三：参数错误报错401

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

如果提示出现如下报错为参数错误，可以看下params.style设置为BUTTON类样式还是ICON类样式，ICON类是华为账号登录按钮的样式，不是华为一键登录按钮的样式，用户在使用华为账号一键登录时错误的使用了ICON类样式。参考[LoginWithHuaweiIDButton（华为账号Button登录组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-huawei-id-button)。
 
```txt
[LOGIN_WITH_HUAWEI_ID_WIDGET] 华为一键登录失败: {"code":401,"message":"Parameter error.Only supports plain text buttons."}
```
 
 
[]()[]()
#### [h2]修改建议

参考[LoginWithHuaweiIDButton（华为账号Button登录组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-huawei-id-button)正确使用style类型。
 
 
[]()[]()
#### 场景四：注销后登录异常服务器返回500

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论


- 首次使用华为账号一键登录可以正常登录，注销之后登录异常。搜索关键字发现一键登录调用成功。
```txt
quickLoginWithHuaweiID success
```
 

- 在排查日志的过程中发现服务器返回了500错误代码，表示服务器端发生了未预料到的问题。说明开发者对一些特殊的情况没有做处理，比如说账号注销之后是否可以登录，后续需要开发者进行排查自己的服务器。
```txt
[http_exec.cpp:401] taskid=-2147483605, size:1693, dns:0.109, connect:0.000, t1s:0.000, firstSend:0.542, firstRecv:227.182, total:227.856, redirect:0.000, errCode:0, RespCode:500, httpVer:3, method:POST
```
 

 
 
[]()[]()
#### [h2]修改建议

手机号调用成功依然无法登录为需求实现异常，开发时应考虑各种场景，包括是否需要支持账号注销，账号注销后能否正常登录等，无法登录时应弹出对应的提示窗。
 
 
[]()[]()
#### 场景五：后端业务处理认为登录源非法

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

如下日志中有明显quickLoginWithHuaweiID success和callback huaweiIDLoginListener，说明华为账号信息已经成功获取，并进入后续回调环节。后续处理逻辑为业务逻辑，且日志打印有"[DID]登录源非法：16"，所以需要排查华为账号信息在后端的业务处理。
 
```txt
quickLoginWithHuaweiID success
callback huaweiIDLoginListener
Succeed in clicking LoginWithHuaweiIDButton.
这是请求头 9697694a-b678-4e99-ae27-cb0544ee09ca183d29ba03494a7b84307984b7393e9e1752734415t7quq6zpna4vpf18
这是请求体undefined
"这是请求头Accept: application/json, text/plain, */*\napp-token: OTY5NzY5NGEtYjY3OC00ZTk5LWFlMjctY2IwNTQ0ZWUwOWNhOjE4M2QyOWJhMDM0OTRhN2I4NDMwNzk4NGI3MzkzZTll\nencSign: a4876208b0134eb95e22ded4deb1b7e8e116c372bd1a67df08d4b16225ac2d53\ntimestamp: 1752734415\nrandomNumber: t7quq6zpna4vpf18"
这是AppToken[object Object]
加密后的明文:LQr2XOothnGibwv+R/fsLc9lsXa4pqjdlxqGvaDDO+Ni6zWK0v9gdv+HLKSL6oomOImENCMrgEmOp8M8n628KAMnkuUHsbBOw0SNix2dttqgRdrTHYFgk4lc1EpTgaNK/3+YsPUWmTbuo4FoAspyoPoLB4WDRAgssn8As1IeNSdIUyLnW9Iw8IKMZTicOMG0vTd1hKQDUX/3QrQsviH0ta4kKyzy1baD9ytCXNnh7Ydf0Pm2U+GEcLVHd03PCSDbGXWaB7KQ4wAqKBTMhZDGBYp9Lhnj3h2Afmi0hdJijQB3Em9GZoUBx6spiLlWj9/AmIqjcPHY9eyNQpq8Vp7mnnL9rupm4eAITI6XMy3DNpOKa5yTaDL/QMQukpJNvkvr+2HhvAViz31UakNhzi2518BgVT35Ofp04wUQxVHnH0y03xkCmaghlO1kxabywpflmsveKkqOnLAF62fekHWUZA==
这是请求体undefined
"这是请求头Accept: application/json, text/plain, */*"
wpfTag 一键登录返回信息：{
 "code": "0",
 "msg": "请求成功",
 "data": "{\"code\":500,\"prefixId\":\"DID-500\",\"msg\":\"[DID]登录源非法: 16\",\"data\":\"\"}",
 "success": true
}
```
 
华为账号一键登录已成功获取华为账号信息，但后续业务对账号信息处理存在问题，认为登录源非法。
 
 
[]()[]()
#### [h2]修改建议

根据应用业务逻辑，开放华为账号信息作为登录来源，正常登录，并跳转相应信息页面（注册信息补充页面或者主要业务页面）。
 
 
[]()[]()
#### 场景六：服务端获取不到手机号登录失败

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

如在调用loginClick接口时使用的codeStr是通过[AuthorizationWithHuaweiIDResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidresponse)获取的，并不是[LoginWithHuaweiIDButton](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-huawei-id-button)组件获取的，会导致服务端获取不到手机号，无法与应用系统数据库关联，最后登录失败。
 
登录失败的原因是Authorization Code值需要通过LoginWithHuaweiIDButton组件获取。
 
 
[]()[]()
#### [h2]修改建议

使用LoginWithHuaweiIDButton组件中获取Authorization Code，具体实现可参考：[LoginWithHuaweiIDButton（华为账号Button登录组件）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-huawei-id-button)。
 
 
[]()[]()
#### 场景七：网络请求失败报错4002

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

若出现如下报错：请求失败，请检查网络ErrCode:4002。则需要查看是否是自身设计的错误码，含义为JSON解析异常。
 
 
[]()[]()
#### [h2]修改建议

根据应用业务逻辑修改错误码指出的错误，检查JSON格式以确保JSON字符串符合标准格式。
 
 
[]()[]()
#### 场景八：授权登录弹框提示参数错误

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

应用拉起授权登录弹框后提示参数错误，可能由以下原因导致：
 

- 应用侧服务端OAID异常导致报错。

- 未成年模式、重置手机、账号绑定卡片等特殊场景未做对应处理。

 
 
[]()[]()
#### [h2]修改建议


- 排查应用侧服务端OAID异常导致报错的问题，检查云侧是否有包含登录场景的打点日志，如果云侧无日志，则排查端侧。

- 未成年模式、重置手机、账号绑定卡片等场景需有对应弹框提示。

- 账号信息无影响，openID、unionID不会改变。

- 建议记录业务错误码，应用侧进行反馈分析。

 
 
[]()[]()
#### 场景九：Release包点击无反应或报错1001502009

 
[]()[]()
#### [h2]问题现象

应用在使用一键登录时无法跳转至登录成功的页面，页面无反应。
 
 
[]()[]()
#### [h2]定位过程


- 搜索日志关键字quickLoginWithHuaweiID success，查看日志中是否有调用成功。

- 没有调用成功的话需要根据[华为账号一键登录FAQ](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faqs-account-1)进行排查。

- 调用成功后依然无法登录则需要检查代码逻辑方面的问题。

 
 
[]()[]()
#### [h2]分析结论

Release包点击LoginWithHuaweiIDButton后无反应或回调报错1001502009，而Debug包功能正常。日志中1001502009的实际错误信息为"no client_id in metadata"，即华为账号服务初始化时找不到client_id。根因是agconnect-services.json配置文件中client_id字段缺失或为空，以及Release签名证书与HarmonyOS开发者中心后台注册的证书不匹配。Debug包正常是因为Debug使用自动生成的调试签名和调试配置，而Release包需要使用正式签名证书和对应的HarmonyOS开发者中心配置。"点击按钮没反应"是同一根因的另一种表现——按钮组件内部发起的授权请求在初始化阶段即失败，轻则静默无响应，重则通过回调返回内部错误码。
 
 
[]()[]()
#### [h2]修改建议


- 登录HarmonyOS开发者中心后台，进入"我的项目"→选择对应项目→"常规"→"应用信息"，确认client_id和app_id已正确生成（是应用的client_id，不是项目的client_id）。

- 从HarmonyOS开发者中心后台下载最新的agconnect-services.json配置文件，替换工程中entry/src/main/resources/rawfile/（或AppScope/resources/rawfile/）下的旧文件，打开文件确认client_id字段存在且值非空。修复前（client_id缺失或为空）：
```json
{
  "client": {
    "app_id": "your_app_id",
    "client_id": ""
  }
}
```
 
修复后（从HarmonyOS开发者中心后台重新下载）：
 
```json
{
  "client": {
    "app_id": "your_app_id",
    "client_id": "your_correct_client_id_from_agc"
  }
}
```
 

- 在DevEco Studio中配置Release签名证书：File→Project Structure→Signing Configs→release，填写正式签名证书（.p12）、Profile（.p7b）和Certpath（.cer），确保证书已在HarmonyOS开发者中心后台"用户与访问"→"证书管理"/"Profile管理"中注册，且指纹与本地一致。

- 如Release包启用了代码混淆，在obfuscation-rules.txt或consumer-rules.txt中添加keep规则，避免Account Kit相关类被混淆：
```txt
-keep class com.huawei.hms.** { *; }
-keep class ohos.account.** { *; }
```
 

- 重新打Release包安装到真机，点击LoginWithHuaweiIDButton验证是否能正常拉起华为账号授权页并获取authorizationCode。

 
 
[]()[]()
#### 场景十：华为账号一键登录获取的手机号与匿名手机号不符如何解决

 
[]()[]()
#### [h2]问题现象

华为账号A已登录，打开应用，华为账号一键登录页面显示账号A的匿名手机号，使用账号A首次通过华为账号一键登录应用成功后，切换成华为账号B，重新打开应用，华为账号一键登录页面显示账号B的匿名手机号，但登录成功后获取的仍是账号A的明文手机号。
 
 
[]()[]()
#### [h2]定位过程


- 首先获取到匿名手机号，点击华为账号一键登录按钮获取Authorization Code，将该值传给服务端获取Access Token，再通过Access Token获取华为账号绑定号码和UnionID/OpenID。该流程一一对应，正常不会出现问题。

- 根据问题现象分析，考虑该问题在此流程中存在缓存机制，导致获取的手机号与匿名手机号不一致。首先获取到了匿名手机号B，所以获取的Authorization Code的值不会出现问题，由此得知在使用Authorization Code获取Access Token与使用Access Token获取华为账号绑定号码和UnionID/OpenID两个步骤中存在问题。

- 正常Authorization Code只有5分钟有效期，并且用完一次就会失效，所以着重排查使用Access Token获取华为账号绑定号码和UnionID/OpenID步骤中的Access Token是否存在异常。

 
 
[]()[]()
#### [h2]分析结论

应用服务端缓存了Access Token，但是在使用时没有和UnionID进行匹配，导致使用的仍是上一次的Access Token，所以获取的也是上一次的手机号。
 
 
[]()[]()
#### [h2]修改建议

使用Authorization Code获取Access Token后，应用服务端对缓存中的Access Token与获取的UnionID进行匹配，如果不匹配，则更新为获取的Access Token。
