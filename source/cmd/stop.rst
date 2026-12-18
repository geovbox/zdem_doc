.. index:: ! stop
.. _stop:

stop
====

:说明: ``sto[p]`` 计算停止，结束脚本。

:使用方法:

::

    STOP

:实例:

::

   #设置墙的挤压量x方向推进10000.0，每挤压2000.0保存一次计算结果
   IMPLE wall id 1 xmove 10000.0 save 2000.0 print 1000.0 ps 1000.0
   #计算停止
   STOP

手册中的示例脚本都以 ``STOP`` 结束，完整示例见 :ref:`firstexample` 。
