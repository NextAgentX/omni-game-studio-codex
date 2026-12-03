const KEY_DIRECTIONS = new Map([
  ['ArrowUp', 'up'],
  ['KeyW', 'up'],
  ['ArrowLeft', 'left'],
  ['KeyA', 'left'],
  ['ArrowDown', 'down'],
  ['KeyS', 'down'],
  ['ArrowRight', 'right'],
  ['KeyD', 'right'],
]);

export class InputController {
  constructor(root) {
    this.keys = new Set();
    this.pointers = new Map();

    this.onKeyDown = (event) => {
      const direction = KEY_DIRECTIONS.get(event.code);
      if (!direction) return;
      event.preventDefault();
      this.keys.add(direction);
    };

    this.onKeyUp = (event) => {
      const direction = KEY_DIRECTIONS.get(event.code);
      if (direction) this.keys.delete(direction);
    };

    window.addEventListener('keydown', this.onKeyDown);
    window.addEventListener('keyup', this.onKeyUp);
    window.addEventListener('blur', () => this.clear());

    for (const button of root.querySelectorAll('[data-direction]')) {
      const direction = button.dataset.direction;
      button.addEventListener('pointerdown', (event) => {
        event.preventDefault();
        this.pointers.set(event.pointerId, direction);
        button.setPointerCapture(event.pointerId);
      });

      const release = (event) => this.pointers.delete(event.pointerId);
      button.addEventListener('pointerup', release);
      button.addEventListener('pointercancel', release);
      button.addEventListener('lostpointercapture', release);
    }
  }

  getVector() {
    const directions = new Set([...this.keys, ...this.pointers.values()]);
    return {
      x: Number(directions.has('right')) - Number(directions.has('left')),
      z: Number(directions.has('down')) - Number(directions.has('up')),
    };
  }

  clear() {
    this.keys.clear();
    this.pointers.clear();
  }
}
