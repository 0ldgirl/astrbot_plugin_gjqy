from astrbot.core.star.star import star, StarPlugin, command, event
from astrbot.api.message import MessageChain, At, Text

@star
class GroupActionPlugin(StarPlugin):
    """群内互动动作插件"""

    @command("拍")
    async def slap(self):
        """拍@群友"""
        target = self._get_at_target()
        if not target:
            return
        await self._reply_with_at(target, "拍死你")

    @command("踢")
    async def kick(self):
        """踢@群友"""
        target = self._get_at_target()
        if not target:
            return
        await self._reply_with_at(target, "踢飞你")

    @command("丢")
    async def throw(self):
        """丢@群友"""
        target = self._get_at_target()
        if not target:
            return
        await self._reply_with_at(target, "直接把就进垃圾桶")  # 原文如此，保留

    @command("千年杀")
    async def thousand_years_kill(self):
        """千年杀@群友"""
        target = self._get_at_target()
        if not target:
            return
        await self._reply_with_at(target, "使出全力一击无敌千年杀，被贯穿")

    def _get_at_target(self):
        """获取指令中 @ 的目标用户 ID，若未 @ 则发送提示并返回 None"""
        if not self.event.at_list:
            self.event.reply(MessageChain([Text("请 @ 一个群友再使用该指令哦～")]))
            return None
        # 取第一个被 @ 的用户 ID
        return self.event.at_list[0]

    async def _reply_with_at(self, target_id: int, action_text: str):
        """回复：@目标 + 动作文本"""
        chain = MessageChain([
            At(qq=target_id),
            Text(f" {action_text}")
        ])
        await self.event.reply(chain)
