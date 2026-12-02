package dev.intergratepbr;
import java.nio.file.Path;
import java.util.List;
import net.neoforged.neoforge.common.ModConfigSpec;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.config.ModConfig;
public final class ClientConfig {
 static final String INSTANCE_PATH="@instance";
 static final ModConfigSpec SPEC;
 static final ModConfigSpec.ConfigValue<String> PYTHON, SCRIPT, MODELS, SAM2, VANILLA, WORK, PROFILE;
 static final ModConfigSpec.ConfigValue<List<? extends String>> GENERATED_MODS;
 static { var b=new ModConfigSpec.Builder();
 PROFILE=b.define("modelProfile", "legacy_spbr_v1");
 WORK=b.comment("@instance uses intergratepbr beneath this game directory. Relative explicit paths use the launcher working directory.").define("runtimeWork", INSTANCE_PATH);
 PYTHON=b.define("python", "python");
 SCRIPT=b.comment("@instance uses intergratepbr/pbr_surface_diagnostic.py in this game directory.").define("generatorScript", INSTANCE_PATH);
 MODELS=b.comment("@instance uses intergratepbr/models in this game directory.").define("modelRoot", INSTANCE_PATH);
 SAM2=b.comment("@instance uses intergratepbr/sam2, needed only by legacy generation.").define("sam2Source", INSTANCE_PATH);
 VANILLA=b.comment("Legacy setting retained for compatibility; client uses its normal resource manager.").define("approvedVanillaJar", "");
 GENERATED_MODS=b.comment("Texture owners to generate for. [\"*\"] includes all, [] includes none, and minecraft is vanilla. Applies at startup or resource reload.")
  .defineListAllowEmpty("generatedMods",List.of("*"),value->value instanceof String id&&(id.equals("*")||id.matches("[a-z][a-z0-9_]*")));
 SPEC=b.build(); }
 static Path runtimeWork(Path game, String configured) {
  return instancePath(game,configured,"");
 }
 static Path instancePath(Path game,String configured,String child) {
  return INSTANCE_PATH.equals(configured)?game.toAbsolutePath().normalize().resolve("intergratepbr").resolve(child):Path.of(configured).toAbsolutePath().normalize();
 }
 static Path interpreterPath(String configured) {
  var path=Path.of(configured);
  return path.getParent()==null&&path.getRoot()==null?path:path.toAbsolutePath().normalize();
 }
 static void register(ModContainer c) { c.registerConfig(ModConfig.Type.CLIENT,SPEC); }
 private ClientConfig() {}
}
