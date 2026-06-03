export default function GanValidation() {
  const realImages = [
    "/gan/real_samples/Retinitis Pigmentosa2.jpg",
    "/gan/real_samples/Retinitis Pigmentosa11.jpg",
    "/gan/real_samples/Retinitis Pigmentosa14.jpg",
  ];

  const fakeImages = [
    "/gan/fake_samples/rp_gan_0_8.png",
    "/gan/fake_samples/rp_gan_0_6.png",
    "/gan/fake_samples/rp_gan_0_1.png",
  ];

  const epochImages = [
    "/gan/samples/epoch_0.png",
    "/gan/samples/epoch_20.png",
    "/gan/samples/epoch_180.png",
  ];

  return (
    <div className="min-h-screen bg-gray-100 p-6 mt-10">
      <h1 className="text-3xl font-bold text-center mb-6">
        GAN Validation & Visualization
      </h1>

      {/* REAL vs GAN */}
      <div className="bg-white p-6 rounded-xl shadow mb-8">
        <h2 className="text-xl font-semibold mb-4">
          Real vs GAN-Generated Fundus Images
        </h2>

        <div className="grid grid-cols-2 gap-6">
          <div>
            <p className="font-semibold mb-2">Real RP Images</p>
            <div className="grid grid-cols-3 gap-2">
              {realImages.map((img, i) => (
                <img key={i} src={img} className="rounded" />
              ))}
            </div>
          </div>

          <div className="m-3">
            <p className="font-semibold mb-2">GAN-Generated RP Images</p>
            <div className="grid grid-cols-3 m-4">
              {fakeImages.map((img, i) => (
                <img style={{width: "150px", height: "150px"}} key={i} src={img} className="rounded" />
              ))}
            </div>
          </div>
        </div>

        <p className="text-m text-gray-700 mt-4">
          Highlighted retinal structures such as vessel attenuation and pigment
          degeneration patterns are visually consistent between real and
          GAN-generated images.
        </p>
      </div>

      {/* EPOCH PROGRESSION */}
      <div className="bg-white p-6 rounded-xl shadow mb-8">
        <h2 className="text-xl font-semibold mb-4">
          GAN Training Progress Across Epochs
        </h2>

        <div className="grid grid-cols-3 gap-4">
          {epochImages.map((img, i) => (
            <img key={i} src={img} className="rounded" />
          ))}
        </div>

        <p className="text-m text-gray-700 mt-4">
          Image quality improves progressively as GAN training epochs increase,
          demonstrating learning of retinal texture distributions.
        </p>
      </div>

      {/* FID */}
      <div className="bg-white p-6 rounded-xl shadow">
        <h2 className="text-xl font-semibold mb-2 text-center">
          GAN Quantitative Evaluation
        </h2>

        <p>
          <b>FID Score (Real vs GAN):</b> 328.32
        </p>

        <p className="text-m text-gray-700 mt-2">
          Higher FID values are expected in medical imaging tasks due to limited
          datasets and domain mismatch with ImageNet-based feature extractors.
        </p>

        <p className="text-m text-gray-700 mt-2">
          Despite this, qualitative analysis confirms that GAN-generated images
          preserve clinically relevant retinal features, supporting their use
          for data augmentation.
        </p>
      </div>
    </div>
  );
}
