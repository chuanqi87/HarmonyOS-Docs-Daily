[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-141)

[]()[]()  
# 如何定义一个未知类型的对象
 

可使用Record类型，有几个属性就对应几个类型参数，参考代码如下：
 
```ts
const asd: Record<string, number | string> = {
  'name': 'xc',
  'age': 29
}
```
