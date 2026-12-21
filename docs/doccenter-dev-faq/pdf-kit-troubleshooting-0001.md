[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/pdf-kit-troubleshooting-0001)

[]()[]()  
# HarmonyOS PDF预览空白与组件报错问题排查与解决
 

[]()[]()
#### PdfView预览PDF空白

 
[]()[]()
#### [h2]问题现象

使用PdfView组件预览PDF文件时，出现预览失败，显示空白的现象。
 
 
[]()[]()
#### [h2]定位过程

[PdfView预览组件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pdf-pdfview-implements)提供预览PDF文档能力：搜索[loadDocument()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#loaddocument)，检查传入的文件是否属于本地文件，不支持在线预览。
 
 
[]()[]()
#### [h2]分析结论

[PdfView预览组件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pdf-pdfview-implements)提供预览PDF文档能力，由于不支持在线预览，导致预览失败。
 
 
[]()[]()
#### [h2]修改建议

应用需要预览在线PDF文档时，可以先将PDF文件下载到本地，然后再通过PdfView组件进行预览，具体可参见[预览PDF文档](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pdf-pdfview-component)。
 
 
[]()[]()
#### Web组件预览PDF空白

 
[]()[]()
#### [h2]问题现象

使用Web组件预览PDF文件时，出现预览失败，显示空白的现象。
 
 
[]()[]()
#### [h2]定位过程

使用Web组件的PDF文档预览能力：
 

- 搜索[domStorageAccess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#domstorageaccess)，检查是否开启文档对象模型存储接口。

- 搜索Web组件的[src](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-i#weboptions)参数和[loadUrl()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loadurl)接口，检查传入的URL是否正确。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/RPZsnzQRQM--oDBFMzi0rw/note_3.0-zh-cn.png) 

对于加载应用沙箱内PDF文档，检查是否开启应用中文件系统的访问[fileAccess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#fileaccess)权限。
 
Web组件的第一个参数变量src不能通过状态变量（例如：@State）动态更改地址，如需更改，请通过loadUrl()重新加载。
 

 

 
 
[]()[]()
#### [h2]分析结论

使用Web组件的PDF文档预览能力：
 

- 由于未开启Web组件的文档对象模型存储（[domStorageAccess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#domstorageaccess)）接口，导致预览失败。

- 传入Web组件中[src](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-i#weboptions)参数和[loadUrl()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loadurl)接口的URL不正确，导致预览失败。

 
 
[]()[]()
#### [h2]修改建议


- 将[domStorageAccess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#domstorageaccess)的值设置为true，开启文档对象模型存储。

- 正确使用Web组件的[src](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-i#weboptions)参数和[loadUrl()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loadurl)接口加载PDF文件。大致分为预览加载网络PDF文档、预览加载应用沙箱内PDF文档（需要开启应用中文件系统的访问[fileAccess](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#fileaccess)权限）和预览加载本地PDF文档。详情请参考[使用Web组件的PDF文档预览能力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/web-pdf-preview)。

 
 
[]()[]()
#### PdfView报错1011301006

 
[]()[]()
#### [h2]问题现象

使用PdfView组件预览PDF文件时，报错1011301006，提示PDF文档未加载。
 
 
[]()[]()
#### [h2]定位过程

使用PdfView组件预览PDF文件时报错1011301006：检查是否在组件初始化完成后调用了[loadDocument()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#loaddocument)加载PDF文档，以及加载过程是否中断。
 
 
[]()[]()
#### [h2]分析结论

使用PdfView组件预览PDF文件时，文档尚未通过初始化流程加载或加载过程中断，导致报错1011301006，提示PDF文档未加载。详见[1011301006 PDF文档未加载](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-pdf#section1011301006-pdf文档未加载)。
 
 
[]()[]()
#### [h2]修改建议

调用[loadDocument()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#loaddocument)重新触发PDF文档加载过程。
