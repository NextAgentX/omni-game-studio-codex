import * as THREE from 'three';

const PICKUP_POSITIONS = [
  [-6, -5], [-2, -6], [4, -5], [6, 1], [2, 6], [-5, 4],
];
const ARENA_LIMIT = 8.7;
const PLAYER_SPEED = 5.2;
const PICKUP_RADIUS_SQ = 0.95 ** 2;

export class Game {
  constructor(scene, input, ui) {
    this.scene = scene;
    this.input = input;
    this.ui = ui;
    this.score = 0;
    this.elapsed = 0;
    this.pickups = [];
    this.player = this.createPlayer();
    this.scene.add(this.player);
    this.createPickups();

    this.ui.restart.addEventListener('click', () => this.reset());
    this.ui.playAgain.addEventListener('click', () => this.reset());
    this.updateScore();
  }

  createPlayer() {
    const player = new THREE.Group();
    const body = new THREE.Mesh(
      new THREE.IcosahedronGeometry(0.48, 1),
      new THREE.MeshStandardMaterial({
        color: 0x65e7f1,
        emissive: 0x087d95,
        emissiveIntensity: 0.8,
        roughness: 0.32,
        metalness: 0.18,
      }),
    );
    body.position.y = 0.62;
    body.castShadow = false;
    player.add(body);

    const ring = new THREE.Mesh(
      new THREE.TorusGeometry(0.66, 0.025, 6, 36),
      new THREE.MeshBasicMaterial({ color: 0x9cf7ff, transparent: true, opacity: 0.82 }),
    );
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = 0.08;
    player.add(ring);
    player.userData.body = body;
    return player;
  }

  createPickups() {
    const orbGeometry = new THREE.OctahedronGeometry(0.27, 0);
    const orbMaterial = new THREE.MeshStandardMaterial({
      color: 0xffd88a,
      emissive: 0xb6531e,
      emissiveIntensity: 1.1,
      metalness: 0.12,
      roughness: 0.28,
    });
    const ringGeometry = new THREE.TorusGeometry(0.4, 0.018, 5, 28);
    const ringMaterial = new THREE.MeshBasicMaterial({ color: 0xffc977, transparent: true, opacity: 0.75 });

    for (const [x, z] of PICKUP_POSITIONS) {
      const pickup = new THREE.Group();
      const orb = new THREE.Mesh(orbGeometry, orbMaterial);
      const ring = new THREE.Mesh(ringGeometry, ringMaterial);
      ring.rotation.x = -Math.PI / 2;
      pickup.add(orb, ring);
      pickup.position.set(x, 0.85, z);
      this.scene.add(pickup);
      this.pickups.push(pickup);
    }
  }

  update(deltaSeconds) {
    if (this.score === this.pickups.length) return;
    const delta = Math.min(deltaSeconds, 0.05);
    this.elapsed += delta;
    const direction = this.input.getVector();
    const length = Math.hypot(direction.x, direction.z);

    if (length > 0) {
      this.player.position.x += (direction.x / length) * PLAYER_SPEED * delta;
      this.player.position.z += (direction.z / length) * PLAYER_SPEED * delta;
      this.player.rotation.y = Math.atan2(direction.x, direction.z);
    }

    this.player.position.x = THREE.MathUtils.clamp(this.player.position.x, -ARENA_LIMIT, ARENA_LIMIT);
    this.player.position.z = THREE.MathUtils.clamp(this.player.position.z, -ARENA_LIMIT, ARENA_LIMIT);
    this.player.userData.body.position.y = 0.62 + Math.sin(this.elapsed * 4) * 0.045;

    for (const pickup of this.pickups) {
      if (!pickup.visible) continue;
      pickup.rotation.y += delta * 0.85;
      pickup.position.y = 0.85 + Math.sin(this.elapsed * 2 + pickup.position.x) * 0.08;
      const dx = this.player.position.x - pickup.position.x;
      const dz = this.player.position.z - pickup.position.z;
      if (dx * dx + dz * dz < PICKUP_RADIUS_SQ) {
        pickup.visible = false;
        this.score += 1;
        this.updateScore();
      }
    }

    if (this.score === this.pickups.length) this.ui.complete.hidden = false;
  }

  updateScore() {
    this.ui.score.textContent = `${String(this.score).padStart(2, '0')} / ${String(this.pickups.length).padStart(2, '0')}`;
  }

  reset() {
    this.score = 0;
    this.elapsed = 0;
    this.player.position.set(0, 0, 0);
    this.player.rotation.set(0, 0, 0);
    this.input.clear();
    for (const pickup of this.pickups) pickup.visible = true;
    this.ui.complete.hidden = true;
    this.updateScore();
  }
}
