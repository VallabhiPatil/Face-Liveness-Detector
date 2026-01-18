import screen_brightness_control as sbc

# Set brightness to 100% (max brightness)
sbc.set_brightness(30)


#detecting virtual webcam
'''
navigator.mediaDevices.enumerateDevices()
  .then(devices => {
    devices.forEach(device => {
      if (device.kind === 'videoinput') {
        console.log(`Device: ${device.label} - ${device.deviceId}`);
        // Check if the device is a known virtual webcam (using device name or ID)
        if (device.label.toLowerCase().includes('virtual') || device.label.toLowerCase().includes('obs')) {
          alert('Virtual webcam detected!');
        }
      }
    });
  })
  .catch(err => console.error('Error accessing devices:', err));'
  '''
