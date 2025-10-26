class Cube {
    constructor(game){ 
        this.geometry = {
        piceceCornerRadius: 0.12,
        edgeCornerRoundess: 0.15,
        edgeScale: 0.82,
        edgeDepth: 0.01
    }; 
    this.holder = new THREE.objec3D();
    this.object = new THREE.object3D();
    this.animator = new THREE.object3D(); 
    this.holder.add(this.animator);
    this.animator.add(this.object);
    this.game.world.scence.add(this.holder);
}
}
