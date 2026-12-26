const cp=new T.Plane(V(0,1,0),.02);
function render(L,T_,st){U.T.value=T_+20;setL(L,T_,st);r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=true;
 if(L>=3){vc.fov=cam.fov;vc.projectionMatrix.copy(cam.projectionMatrix);vc.position.set(cam.position.x,-cam.position.y,cam.position.z);const d=new T.Vector3();cam.getWorldDirection(d);const up=V(0,1,0).applyQuaternion(cam.quaternion);vc.up.set(-up.x,up.y,-up.z);
  // mirrored view = view * reflect(y); winding fixed by flipping x of the picture
  const R=new T.Matrix4().makeScale(1,-1,1),F=new T.Matrix4().makeScale(-1,1,1);const wv=new T.Matrix4().multiplyMatrices(F,new T.Matrix4().multiplyMatrices(cam.matrixWorldInverse,R));vc.matrixAutoUpdate=false;vc.matrixWorldAutoUpdate=false;vc.matrixWorldInverse.copy(wv);vc.matrixWorld.copy(wv).invert();vc.projectionMatrixInverse.copy(vc.projectionMatrix).invert();
  U.tm.value.set(-.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(cam.projectionMatrix).multiply(cam.matrixWorldInverse);U.tm.value.set(-.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1);U.tm.value.multiply(vcP(cam)).multiply(new T.Matrix4().multiplyMatrices(cam.matrixWorldInverse,R));
  ground.visible=false;meshes.grass.visible=false;rain.visible=false;r.clippingPlanes=[cp];r.setRenderTarget(rtR);r.clear();r.render(s,vc);r.clippingPlanes=[];ground.visible=meshes.grass.visible=rain.visible=true;r.shadowMap.needsUpdate=false}
 r.setRenderTarget(rtS);r.clear();r.render(s,cam);
 if(L>0){aoM.uniforms.foc.value=.5/Math.tan(cam.fov*Math.PI/360);pass(aoM,rtA);if(L>=5)pass(fogM,rtF)}
 if(L>=4){let src=brM;pass(brM,rtB[0][0]);rtB.forEach(([a,b],i)=>{if(i){blM.uniforms.t.value=rtB[i-1][0].texture;blM.uniforms.d.value.set(0,0);pass(blM,a)}for(const [f,t,x,y] of[[a,b,1,0],[b,a,0,1]]){blM.uniforms.t.value=f.texture;blM.uniforms.d.value.set(x*1.3/a.width,y*1.3/a.height);pass(blM,t)}})}
 pass(fin,null)}
const vcP=c=>c.projectionMatrix;
