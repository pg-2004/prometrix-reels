"""gpt-image edit through CAST's OpenAI image service, billed via credit_service.record_image, uploaded to the project.
  python img_edit.py <in.png> <out.png> <prompt-file>"""
import asyncio, json, os, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                       # noqa: E402
from services import credit_service                                                # noqa: E402
from services.openai_image_service import generate_image_from_reference_bytes_openai  # noqa: E402

HERE = Path(__file__).parent
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None


async def main(src, out, prompt_file):
    prompt = Path(prompt_file).read_text(encoding="utf-8")
    img, mime, model = await generate_image_from_reference_bytes_openai(Path(src).read_bytes(), prompt, aspect_ratio="2:3")
    await credit_service.record_image(model_name=model, tenant_id=TENANT, images=1, endpoint="/reel-lab/assets/generate",
                                      metadata={"project_id": PID, "note": Path(out).name})
    Path(out).write_bytes(img); print("wrote", out, model, len(img))


if __name__ == "__main__":
    asyncio.run(main(*sys.argv[1:4]))
