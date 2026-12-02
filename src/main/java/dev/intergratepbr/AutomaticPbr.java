package dev.intergratepbr;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.ModContainer;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.api.distmarker.Dist;
@Mod(value="intergratepbr", dist=Dist.CLIENT)
public final class AutomaticPbr {
 public static final String MOD_ID="intergratepbr";
 public AutomaticPbr(IEventBus bus, ModContainer container) { ClientConfig.register(container); GenerationBridge.register(bus); }
}
