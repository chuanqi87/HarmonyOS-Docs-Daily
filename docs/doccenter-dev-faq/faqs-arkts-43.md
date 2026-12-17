[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-43)

[]()[]()  
# 在ArkTS的主线程中使用await会堵塞主线程吗
 

await会挂起当前异步任务，等待条件满足后唤醒执行，主线程可处理其他任务。
