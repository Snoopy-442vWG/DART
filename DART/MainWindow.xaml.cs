using System;
using System.IO;
using System.Windows;
using Microsoft.Web.WebView2.Core;

namespace DART
{
    public partial class MainWindow : Window
    {
        public MainWindow()
        {
            InitializeComponent();
            Loaded += OnLoaded;
        }

        private async void OnLoaded(object sender, RoutedEventArgs e)
        {
            try
            {
                var userDataFolder = Path.Combine(
                    Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                    "DART", "WebView2");
                Directory.CreateDirectory(userDataFolder);

                var env = await CoreWebView2Environment.CreateAsync(null, userDataFolder);
                await webView.EnsureCoreWebView2Async(env);

                webView.CoreWebView2.Settings.AreDevToolsEnabled = false;
                webView.CoreWebView2.Settings.AreDefaultContextMenusEnabled = true;
                webView.CoreWebView2.Settings.IsStatusBarEnabled = false;

                // External links (target="_blank" in the ABOUT dialog, the "Update
                // available" badge, etc.) are opened in the user's default web
                // browser instead of a new WebView2 window. Restricted to https
                // URLs so a hostile page couldn't push file://, javascript:, etc.
                webView.CoreWebView2.NewWindowRequested += (sender, args) =>
                {
                    args.Handled = true;
                    try
                    {
                        if (!string.IsNullOrEmpty(args.Uri) &&
                            args.Uri.StartsWith("https://", StringComparison.OrdinalIgnoreCase))
                        {
                            System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo
                            {
                                FileName = args.Uri,
                                UseShellExecute = true
                            });
                        }
                    }
                    catch { /* best effort -- don't crash DART if link opening fails */ }
                };

                var resourcesPath = Path.Combine(AppContext.BaseDirectory, "Resources");
                webView.CoreWebView2.SetVirtualHostNameToFolderMapping(
                    "dart.local", resourcesPath, CoreWebView2HostResourceAccessKind.Allow);

                webView.CoreWebView2.Navigate("https://dart.local/index.html");
            }
            catch (Exception ex)
            {
                webView.Visibility = Visibility.Collapsed;
                statusText.Visibility = Visibility.Visible;
                statusText.Text =
                    "DART could not initialise the WebView2 runtime:\n\n" +
                    ex.Message + "\n\n" +
                    "Install the Microsoft Edge WebView2 Runtime (free from Microsoft) and relaunch DART:\n" +
                    "https://developer.microsoft.com/microsoft-edge/webview2/";
            }
        }
    }
}
