import java.awt.*;
import javax.swing.*;

class InternSrchBuilder extends UIBuilder {

  private JTextField txtAddress = new JTextField(20);
  private JTextField txtIdNumber = new JTextField(15);
  private JTextField txtEmail = new JTextField(20);
  private JTextField txtInstitute = new JTextField(15);
  private JTextField txtPhone = new JTextField(15);

  public void addUIControls() {
    searchUI = new JPanel();
    
    // Etiquetas en español según la solicitud
    JLabel lblAddress = new JLabel("Address:");
    JLabel lblIdNumber = new JLabel("ID:");
    JLabel lblEmail = new JLabel("E-mail:");
    JLabel lblInstitute = new JLabel("Education Institute:");
    JLabel lblPhone = new JLabel("Phone number:");

    GridBagLayout gridbag = new GridBagLayout();
    searchUI.setLayout(gridbag);
    GridBagConstraints gbc = new GridBagConstraints();
    gbc.anchor = GridBagConstraints.WEST;

    // Agregar componentes al panel
    searchUI.add(lblAddress);
    searchUI.add(txtAddress);
    searchUI.add(lblIdNumber);
    searchUI.add(txtIdNumber);
    searchUI.add(lblEmail);
    searchUI.add(txtEmail);
    searchUI.add(lblInstitute);
    searchUI.add(txtInstitute);
    searchUI.add(lblPhone);
    searchUI.add(txtPhone);

    gbc.insets.top = 5;
    gbc.insets.bottom = 5;
    gbc.insets.left = 5;
    gbc.insets.right = 5;

    // Establecer restricciones para las etiquetas
    gbc.gridx = 0; gbc.gridy = 0; gridbag.setConstraints(lblAddress, gbc);
    gbc.gridx = 0; gbc.gridy = 1; gridbag.setConstraints(lblIdNumber, gbc);
    gbc.gridx = 0; gbc.gridy = 2; gridbag.setConstraints(lblEmail, gbc);
    gbc.gridx = 0; gbc.gridy = 3; gridbag.setConstraints(lblInstitute, gbc);
    gbc.gridx = 0; gbc.gridy = 4; gridbag.setConstraints(lblPhone, gbc);

    // Establecer restricciones para los campos de texto
    gbc.anchor = GridBagConstraints.WEST;
    gbc.gridx = 1; gbc.gridy = 0; gridbag.setConstraints(txtAddress, gbc);
    gbc.gridx = 1; gbc.gridy = 1; gridbag.setConstraints(txtIdNumber, gbc);
    gbc.gridx = 1; gbc.gridy = 2; gridbag.setConstraints(txtEmail, gbc);
    gbc.gridx = 1; gbc.gridy = 3; gridbag.setConstraints(txtInstitute, gbc);
    gbc.gridx = 1; gbc.gridy = 4; gridbag.setConstraints(txtPhone, gbc);
  }

  public void initialize() {
    // Valores iniciales
    txtAddress.setText("City, Country");
    txtIdNumber.setText("0000000000");
    txtEmail.setText("example@institute.edu");
    txtInstitute.setText("University Name");
    txtPhone.setText("000-000-0000");
  }

  public String getSQL() {
    // Generación de la sentencia SQL para la tabla 'Intern'
    return ("Select * from Intern where Address='" +
            txtAddress.getText() + "'" + " and ID_Number='" +
            txtIdNumber.getText() + "' and Email='" +
            txtEmail.getText() + "' and Institute='" +
            txtInstitute.getText() + "' and Phone='" +
            txtPhone.getText() + "'");
  }
}