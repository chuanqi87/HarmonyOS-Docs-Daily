[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-23)

[]()[]()  
# pthread创建的线程中如何读取rawfile
 

可在线程安全函数中读取。
 

- 在UI主线程中获取并保存资源文件对象。

- 创建线程安全的函数。

- 在非UI主线程中调用线程安全函数。

- 在线程安全函数中，读取rawfile目录下的文件资源。
