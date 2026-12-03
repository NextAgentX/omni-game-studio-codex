import * as THREE from 'three';
import { Game } from './game.js';
import { InputController } from './input.js';
import './style.css';

const root = document.querySelector('#game');
const canvas = document.querySelector('#game-canvas');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'low-power' });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.setClearColor(0x080d17, 1);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x080d17);
scene.fog = new THREE.Fog(0x080d17, 18, 38);

const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 60);
camera.position.set(0, 13.5, 15.5);
camera.lookAt(0, 0, 0);

scene.add(new THREE.HemisphereLight(0xa8d7ff, 0x17202b, 1.7));
const keyLight = new THREE.DirectionalLight(0xb9e5ff, 2.2);
keyLight.position.set(-5, 12, 7);
scene.add(keyLight);

const floor = new THREE.Mesh(
  new THREE.PlaneGeometry(20, 20),
  new THREE.MeshStandardMaterial({ color: 0x101b28, roughness: 0.92, metalness: 0.04 }),
);
floor.rotation.x = -Math.PI / 2;
floor.position.y = -0.04;
scene.add(floor);

const grid = new THREE.GridHelper(20, 20, 0x2c5870, 0x1b3444);
grid.position.y = 0.005;
scene.add(grid);

const borderMaterial = new THREE.MeshStandardMaterial({ color: 0x243a4b, roughness: 0.72 });
for (const [x, z, sx, sz] of [
  [0, -9.85, 20, 0.3], [0, 9.85, 20, 0.3], [-9.85, 0, 0.3, 20], [9.85, 0, 0.3, 20],
]) {
  const border = new THREE.Mesh(new THREE.BoxGeometry(sx, 0.35, sz), borderMaterial);
  border.position.set(x, 0.12, z);
  scene.add(border);
}

const input = new InputController(root);
const game = new Game(scene, input, {
  score: document.querySelector('#score'),
  complete: document.querySelector('#complete'),
  restart: document.querySelector('#restart'),
  playAgain: document.querySelector('#play-again'),
});

function resizeRenderer() {
  const width = root.clientWidth;
  const height = root.clientHeight;
  if (width === 0 || height === 0) return;
  renderer.setSize(width, height, false);
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
}

window.addEventListener('resize', resizeRenderer);
resizeRenderer();

let previousTime = 0;
function frame(time) {
  requestAnimationFrame(frame);
  const delta = previousTime === 0 ? 0 : (time - previousTime) / 1000;
  previousTime = time;
  game.update(delta);
  renderer.render(scene, camera);
}
requestAnimationFrame(frame);
