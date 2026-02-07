import { useEffect, useRef } from "react";
import * as PIXI from "pixi.js";

export default function PixelCanvas({ color = "#ffd166", label = "AO" }) {
  const canvasRef = useRef(null);

  useEffect(() => {
    let mounted = true;
    const app = new PIXI.Application();

    const setup = async () => {
      await app.init({
        width: 64,
        height: 64,
        background: "#0f1826",
        antialias: false
      });

      if (!mounted || !canvasRef.current) {
        return;
      }

      canvasRef.current.appendChild(app.canvas);

      const graphic = new PIXI.Graphics();
      graphic.beginFill(color);
      graphic.drawRect(8, 8, 48, 48);
      graphic.endFill();
      graphic.beginFill("#111b28");
      graphic.drawRect(18, 18, 28, 28);
      graphic.endFill();
      app.stage.addChild(graphic);

      const text = new PIXI.Text(label, {
        fontFamily: "monospace",
        fontSize: 12,
        fill: "#fefefe"
      });
      text.x = 20;
      text.y = 22;
      app.stage.addChild(text);
    };

    setup();

    return () => {
      mounted = false;
      app.destroy(true, { children: true });
      if (canvasRef.current) {
        canvasRef.current.innerHTML = "";
      }
    };
  }, [color, label]);

  return <div className="pixel-canvas" ref={canvasRef} />;
}
