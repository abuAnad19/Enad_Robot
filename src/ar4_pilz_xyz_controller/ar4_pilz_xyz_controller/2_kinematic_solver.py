#!/usr/bin/env python3
import ikpy.chain
import numpy as np
from pathlib import Path


# Resolve the URDF path relative to this script's package directory
urdf_file = Path(__file__).resolve().parents[1] / "urdf" / "enad.urdf"
if not urdf_file.exists():
	raise FileNotFoundError(f"URDF file not found: {urdf_file}\nMake sure the package is installed or run from the package root.")

kuka_robot = ikpy.chain.Chain.from_urdf_file(str(urdf_file))
T=kuka_robot.forward_kinematics([0] * 9)

print("\nTransformation Matrix :\n",T)
angles=kuka_robot.inverse_kinematics([2.2,1.2,1.2])
print("\nAngles Computer\n",angles)
angles=np.delete(angles, [0,7,8])
print("\nCorrected Angles \n",list(angles))